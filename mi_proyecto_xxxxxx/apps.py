import os
import secrets
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash
from models.usuario import db, Empleado, Inventario, OrdenVenta

app = Flask(__name__)

# Configuración de seguridad y base de datos
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', secrets.token_hex(32))
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@127.0.0.1/logicon'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Configuración de Login
login_manager = LoginManager(app)
login_manager.login_view = 'login'


@login_manager.user_loader
def load_user(user_id):
    return Empleado.query.get(int(user_id))


# --- RUTAS DE NAVEGACIÓN ---
@app.route('/')
@login_required
def index():
    return render_template('index.html')


# --- MÓDULO USUARIOS ---
@app.route('/usuarios')
@login_required
def lista_usuarios():
    users = Empleado.query.filter_by(activo=1).all()
    return render_template('usuarios.html', usuarios=users)


# --- MÓDULO VENTAS (REPORTES) ---
@app.route('/ventas')
@login_required
def lista_ventas():
    ventas_registradas = OrdenVenta.query.all()
    return render_template('ventas.html', ventas=ventas_registradas)


# --- MÓDULO INVENTARIO ---
@app.route('/productos')
@login_required
def productos():
    # Usamos la clase Inventario
    items = Inventario.query.filter_by(activo=1).all()
    return render_template('productos.html', productos=items)


@app.route('/eliminar_producto/<int:id_producto>')
@login_required
def eliminar_producto(id_producto):
    producto = Inventario.query.get_or_404(id_producto)
    try:
        producto.activo = 0  # Soft-delete (desactivar)
        db.session.commit()
        flash('Producto desactivado del inventario', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar: {str(e)}', 'danger')
    return redirect(url_for('productos'))


# --- REGISTRO DE VENTAS (CONTROL DE STOCK) ---
@app.route('/registrar_venta', methods=['POST'])
@login_required
def registrar_venta():
    id_prod = request.form.get('id_producto')
    cantidad = request.form.get('cantidad', type=int)  # Importante: convertir a entero

    producto = Inventario.query.get(id_prod)

    if producto and cantidad and producto.stock >= cantidad and cantidad > 0:
        try:
            # 1. Crear el registro de la venta
            nueva_venta = OrdenVenta(
                total=float(producto.precio) * cantidad,
                id_empleado=current_user.id_empleado,
                id_cliente=1  # ID por defecto según tu PDF
            )

            # 2. Restar stock al inventario
            producto.stock -= cantidad

            db.session.add(nueva_venta)
            db.session.commit()
            flash(f'Venta exitosa: {producto.nombre_producto} (-{cantidad})', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error en la base de datos: {str(e)}', 'danger')
    else:
        flash('Error: Stock insuficiente o cantidad no válida', 'warning')

    return redirect(url_for('productos'))


# --- RUTAS PARA CREAR PRODUCTOS (FORMULARIO) ---
@app.route('/crear_producto', methods=['GET', 'POST'])
@login_required
def crear_producto():
    # Asegúrate de tener ProductoForm importado desde tu archivo de formularios
    from form.inventario import ProductoForm
    form = ProductoForm()
    if form.validate_on_submit():
        nuevo = Inventario(
            nombre_producto=form.nombre_producto.data,
            descripcion=form.descripcion.data,
            precio=form.precio.data,
            stock=form.stock.data,
            id_proveedor=form.id_proveedor.data,
            activo=1
        )
        db.session.add(nuevo)
        db.session.commit()
        flash('Producto agregado correctamente', 'success')
        return redirect(url_for('productos'))
    return render_template('crear_producto.html', form=form)


# --- SISTEMA DE ACCESO ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = Empleado.query.filter_by(usuario=request.form['usuario']).first()
        if user and check_password_hash(user.password, request.form['password']):
            login_user(user)
            return redirect(url_for('index'))
        flash('Usuario o contraseña incorrectos', 'danger')
    return render_template('login.html')


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)
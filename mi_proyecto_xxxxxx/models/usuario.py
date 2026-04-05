from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

# --- NIVEL 1: TABLAS MAESTRAS (Sin dependencias) ---

class Cliente(db.Model):
    __tablename__ = 'cliente'
    id_cliente = db.Column(db.Integer, primary_key=True) # [cite: 2]
    razon_social = db.Column(db.String(150), nullable=False) # [cite: 2]
    telefono = db.Column(db.String(20)) # [cite: 2]
    tipo_cliente = db.Column(db.String(50)) # [cite: 2]

class Conductor(db.Model):
    __tablename__ = 'conductor'
    id_cond = db.Column(db.Integer, primary_key=True) # [cite: 6]
    nombre = db.Column(db.String(100), nullable=False) # [cite: 6]
    licencia = db.Column(db.String(50)) # [cite: 6]
    telefono = db.Column(db.String(20)) # [cite: 6]

class Empleado(db.Model, UserMixin):
    __tablename__ = 'empleado'
    id_empleado = db.Column(db.Integer, primary_key=True) #
    nombre = db.Column(db.String(100)) #
    cargo = db.Column(db.String(100)) #
    departamento = db.Column(db.String(100)) #
    usuario = db.Column(db.String(50), unique=True) #
    password = db.Column(db.String(255)) #
    activo = db.Column(db.Integer, default=1) # 1 para activo, 0 para "borrado"

    def get_id(self):
        return str(self.id_empleado)

class Proveedor(db.Model):
    __tablename__ = 'proveedor'
    id_prov = db.Column(db.Integer, primary_key=True) # [cite: 30]
    nombre = db.Column(db.String(100), nullable=False) # [cite: 30]
    contacto = db.Column(db.String(100)) # [cite: 30]
    categoria = db.Column(db.String(100)) # [cite: 30]

# --- NIVEL 2: TABLAS CON DEPENDENCIAS SIMPLES ---

class Vehiculo(db.Model):
    __tablename__ = 'vehiculo'
    id_vehiculo = db.Column(db.Integer, primary_key=True) # [cite: 34]
    placa = db.Column(db.String(20), unique=True) # [cite: 34]
    capacidad = db.Column(db.String(50)) # [cite: 34]
    id_cond = db.Column(db.Integer, db.ForeignKey('conductor.id_cond')) # [cite: 34]

class Inventario(db.Model): # Antes: Producto
    __tablename__ = 'inventario'

    id_producto = db.Column(db.Integer, primary_key=True)
    nombre_producto = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(255))
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    fecha_caducidad = db.Column(db.Date)
    id_proveedor = db.Column(db.Integer, db.ForeignKey('proveedor.id_prov'))
    activo = db.Column(db.Integer, default=1)

# --- NIVEL 3: PROCESOS Y TRANSACCIONES ---

class OrdenVenta(db.Model):
    __tablename__ = 'orden_venta'
    id_orden = db.Column(db.Integer, primary_key=True) # [cite: 26]
    fecha = db.Column(db.Date, default=datetime.utcnow) # [cite: 26]
    total = db.Column(db.Numeric(10, 2)) # [cite: 26]
    id_cliente = db.Column(db.Integer, db.ForeignKey('cliente.id_cliente')) # [cite: 26]
    id_empleado = db.Column(db.Integer, db.ForeignKey('empleado.id_empleado')) # [cite: 26]

class DetalleVenta(db.Model):
    __tablename__ = 'detalle_venta'
    id_detalle = db.Column(db.Integer, primary_key=True) # [cite: 10]
    id_orden = db.Column(db.Integer, db.ForeignKey('orden_venta.id_orden')) # [cite: 10]
    id_producto = db.Column(db.Integer, db.ForeignKey('inventario.id_producto')) # [cite: 10]
    cantidad = db.Column(db.Integer, nullable=False) # [cite: 10]
    subtotal = db.Column(db.Numeric(10, 2)) # [cite: 10]

class Envio(db.Model):
    __tablename__ = 'envio'
    id_envio = db.Column(db.Integer, primary_key=True) # [cite: 18]
    direccion = db.Column(db.String(200)) # [cite: 18]
    estado = db.Column(db.String(50)) # [cite: 18]
    id_orden = db.Column(db.Integer, db.ForeignKey('orden_venta.id_orden')) # [cite: 18]
    id_vehiculo = db.Column(db.Integer, db.ForeignKey('vehiculo.id_vehiculo')) # [cite: 18]
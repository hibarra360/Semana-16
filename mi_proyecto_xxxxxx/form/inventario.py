from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DecimalField, IntegerField, DateField, SubmitField
from wtforms.validators import DataRequired, NumberRange, Length


class ProductoForm(FlaskForm):
    # nombre_producto coincide con la columna de tu base de datos
    nombre_producto = StringField('Nombre del Producto',
                                  validators=[
                                      DataRequired(message="El nombre es obligatorio"),
                                      Length(max=100)
                                  ])

    # precio debe permitir decimales (Numeric(10,2) en SQL)
    precio = DecimalField('Precio de Venta',
                          validators=[
                              DataRequired(message="Ingrese un precio válido"),
                              NumberRange(min=0.01, message="El precio debe ser mayor a 0")
                          ],
                          places=2)

    # stock debe ser un número entero
    stock = IntegerField('Stock Inicial',
                         validators=[
                             DataRequired(message="Ingrese la cantidad en inventario"),
                             NumberRange(min=0, message="El stock no puede ser negativo")
                         ])

    # fecha_caducidad es importante según tu PDF
    fecha_caducidad = DateField('Fecha de Caducidad',
                                format='%Y-%m-%d',
                                validators=[DataRequired(message="Seleccione una fecha")],
                                render_kw={"type": "date"})  # Esto hace que aparezca el calendario en el navegador

    # id_proveedor para vincularlo con la tabla proveedor
    id_proveedor = IntegerField('ID del Proveedor',
                                validators=[DataRequired(message="El ID del proveedor es necesario")])

    # descripcion (la columna que agregamos para evitar el Error 500)
    descripcion = TextAreaField('Descripción / Detalles',
                                validators=[Length(max=255)])

    submit = SubmitField('Guardar en Inventario')
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
from models.usuario import Empleado


class RegistroForm(FlaskForm):
    # Campo para el nombre completo
    nombre = StringField('Nombre Completo',
                         validators=[DataRequired(), Length(min=3, max=100)])

    # Campo para el cargo (puedes usar StringField o SelectField)
    cargo = StringField('Cargo / Puesto',
                        validators=[DataRequired()])

    # Campo para el departamento
    departamento = StringField('Departamento',
                               validators=[DataRequired()])

    # Campo para el nombre de usuario
    usuario = StringField('Nombre de Usuario',
                          validators=[DataRequired(), Length(min=4, max=50)])

    # Campo para la contraseña
    password = PasswordField('Contraseña',
                             validators=[DataRequired(), Length(min=6)])

    # Confirmación de contraseña para evitar errores de escritura
    confirm_password = PasswordField('Confirmar Contraseña',
                                     validators=[DataRequired(),
                                                 EqualTo('password', message='Las contraseñas deben coincidir')])

    submit = SubmitField('Registrar Empleado')

    # Validación personalizada para que no se repitan nombres de usuario
    def validate_usuario(self, usuario):
        user = Empleado.query.filter_by(usuario=usuario.data).first()
        if user:
            raise ValidationError('Ese nombre de usuario ya está en uso. Por favor elige otro.')
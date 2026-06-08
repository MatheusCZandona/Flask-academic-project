from flask_wtf import FlaskForm

from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    SelectField
)

from wtforms.validators import (
    DataRequired,
    EqualTo,
    Length
)

class LoginForm(FlaskForm):

    usuario = StringField(
        'Nome do usuário',
        validators=[DataRequired()]
    )

    senha = PasswordField(
        'Senha',
        validators=[DataRequired()]
    )

    submit = SubmitField('Entrar')


class CadastroForm(FlaskForm):

    tipo_usuario = SelectField(
        'Tipo de Usuário',
        choices=[
            ('aluno', 'Aluno'),
            ('professor', 'Professor'),
            ('administrador', 'Administrador')
        ],
        validators=[DataRequired()]
    )

    identificador = StringField(
        'CPF OU MATRICULA',
        validators=[DataRequired()]
    )

    username = StringField(
        'Informe o nome de usuario',
        validators=[DataRequired()]
    )

    senha = PasswordField(
        'Senha',
        validators=[DataRequired(), Length(min=2)]
    )

    confirmar_senha = PasswordField(
        'Confirmar Senha',
        validators=[
            DataRequired(),
            EqualTo('senha')
        ]
    )

    submit = SubmitField('Cadastrar')
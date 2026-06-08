from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, login_user, logout_user
from apps.extensions import db
from apps.models import (
    Aluno,
    Usuario,
    Professor,
    Admins
)
from .forms import LoginForm, CadastroForm
from werkzeug.security import generate_password_hash, check_password_hash

bp_auth = Blueprint('auth', __name__)


@bp_auth.route('/cadastro', methods=['GET', 'POST'])
def cadastrar():

    form = CadastroForm()

    if form.validate_on_submit():

        user = form.tipo_usuario.data
        cpf = form.identificador.data
        username = form.username.data
        senha = form.senha.data
        confirm = form.confirmar_senha.data

        if senha != confirm:
            return render_template(
                'auth/cadastro.html',
                form=form,
                erro='Senhas diferentes'
            )

        if user == 'professor':

            professor = Professor.query.filter_by(cpf=cpf).first()

            if not professor:
                return render_template(
                    'auth/cadastro.html',
                    form=form,
                    erro='Professor não encontrado.'
                )

            if professor.usuario_id:
                return render_template(
                    'auth/cadastro.html',
                    form=form,
                    erro='Usuário já cadastrado.'
                )

            senha_hash = generate_password_hash(senha)

            novouser = Usuario(
                login=username,
                senha=senha_hash,
                tipo=user
            )

            db.session.add(novouser)
            db.session.flush()

            professor.usuario_id = novouser.id

            db.session.commit()

            return redirect('/login')
        
        elif user == 'aluno':

            aluno = Aluno.query.filter_by(matricula=cpf).first()

            if not aluno:
                return render_template(
                    'auth/cadastro.html',
                    form=form,
                    erro='Aluno não encontrado.'
                )

            if aluno.usuario_id:
                return render_template(
                    'auth/cadastro.html',
                    form=form,
                    erro='Usuário já cadastrado.'
                )

            senha_hash = generate_password_hash(senha)

            novouser = Usuario(
                login=username,
                senha=senha_hash,
                tipo=user
            )

            db.session.add(novouser)
            db.session.flush()

            aluno.usuario_id = novouser.id

            db.session.commit()

            return redirect('/login')
        
        if user == 'administrador':

            admin = Admins.query.filter_by(cpf=cpf).first()

            if not admin:
                return render_template(
                    'auth/cadastro.html',
                    form=form,
                    erro='Admin não encontrado.'
                )

            if admin.usuario_id:
                return render_template(
                    'auth/cadastro.html',
                    form=form,
                    erro='Admin já cadastrado.'
                )

            senha_hash = generate_password_hash(senha)

            novouser = Usuario(
                login=username,
                senha=senha_hash,
                tipo=user
            )

            db.session.add(novouser)
            db.session.flush()

            admin.usuario_id = novouser.id

            db.session.commit()

            return redirect('/login')

        else:
            return render_template(
                'auth/cadastro.html',
                form=form,
                erro='Tipo de usuário inválido.'
            )

    return render_template(
        'auth/cadastro.html',
        form=form
    )

@bp_auth.route('/login', methods=['GET', 'POST'])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = form.usuario.data

        usuario = Usuario.query.filter_by(login=user).first()

        if not usuario or not check_password_hash(usuario.senha, form.senha.data):
            print("usuario nao encontrado")
            return render_template(
                'auth/login.html',
                form=form,
                erro='Usuário não encontrado ou senha incorreta.'
            )

        login_user(usuario)

        return redirect(
            url_for('home')
        )

    return render_template(
        'auth/login.html',
        form=form
    )

@bp_auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
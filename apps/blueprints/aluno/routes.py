from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_user, login_required, logout_user, current_user
from apps.extensions import db
from apps.models import Aluno, AlunoCcr

bp_alunos = Blueprint('alunos', __name__)

@bp_alunos.route('/', methods=['GET'])
@login_required
def mostrar_alunos(): #mostra todos alunos
    return

@bp_alunos.route('/apcurso', methods=['GET'])
@login_required
def mostrar_alunos_p_curso():  #agrupa alinos p curso
    return

@bp_alunos.route('/ccrsda', methods=['GET'])
@login_required
def mostrar_ccrs_do_aluno(): #mostra as materias de cada aluno
    return


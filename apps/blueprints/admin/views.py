from apps.extensions import db
from apps.models import (
    Aluno,
    Professor,
    Ccr,
    Curso
)
from .views_base import AdminOnlyModelView

# =========================
# ALUNOS
# =========================

class AlunoAdmin(AdminOnlyModelView):

    column_list = (
        'matricula',
        'nome',
        'id_curso',
        'usuario_id'
    )

    form_columns = (
        'matricula',
        'nome',
        'id_curso',
        'usuario_id'
    )

    column_searchable_list = (
        'matricula',
        'nome'
    )

    column_filters = (
        'id_curso',
    )

    can_view_details = True

# =========================
# PROFESSORES
# =========================

class ProfessorAdmin(AdminOnlyModelView):

    column_list = (
        'cpf',
        'nome',
        'id_curso',
        'usuario_id'
    )

    form_columns = (
        'cpf',
        'nome',
        'id_curso',
        'usuario_id'
    )

    column_searchable_list = (
        'cpf',
        'nome'
    )

    column_filters = (
        'id_curso',
        'usuario_id'
    )

    can_view_details = True

# =========================
# CCR
# =========================

class CcrAdmin(AdminOnlyModelView):

    column_list = (
        'id_ccr',
        'nome',
        'id_curso',
        'cpf_professor'
    )

    form_columns = (
        'nome',
        'id_curso',
        'cpf_professor'
    )

    column_searchable_list = (
        'nome',
    )

    column_filters = (
        'id_curso',
    )

    can_view_details = True

# =========================
# CURSOS
# =========================

class CursoAdmin(AdminOnlyModelView):

    column_list = (
        'id_curso',
        'nome'
    )

    form_columns = (
        'nome',
    )

    column_searchable_list = (
        'nome',
    )

    can_view_details = True


class AdminAdmin(AdminOnlyModelView):

    column_list = (
        'cpf',
        'nome',
        'usuario_id'
    )

    form_columns = (
        'cpf',
        'nome',
        'usuario_id'
    )

    column_searchable_list = (
        'cpf',
        'nome'
    )

    column_filters = (
        'usuario_id',
    )

    can_view_details = True

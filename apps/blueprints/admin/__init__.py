from apps.extensions import admin, db

from .views import (
    AlunoAdmin,
    ProfessorAdmin,
    CcrAdmin,
    CursoAdmin,
    AdminAdmin
)
from apps.models import (
    Aluno,
    Professor,
    Ccr,
    Curso,
    Admins
)

def init_app(app):
    admin.add_view(
        AlunoAdmin(Aluno, db.session)
    )
    admin.add_view(
        ProfessorAdmin(Professor, db.session)
    )
    admin.add_view(
        CcrAdmin(Ccr, db.session)
    )
    admin.add_view(
        CursoAdmin(Curso, db.session)
    )
    admin.add_view(
        AdminAdmin(Admins, db.session)
    )
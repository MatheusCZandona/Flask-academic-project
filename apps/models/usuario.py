from flask_login import UserMixin
from apps.extensions import db

class Usuario(db.Model, UserMixin):

    __tablename__ = 'usuario'
    __table_args__ = {'schema': 'seguranca'}

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    login = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    senha = db.Column(
        db.String(200),
        nullable=False
    )

    tipo = db.Column(
        db.String(20),
        nullable=False
    )

    aluno = db.relationship(
        'Aluno',
        back_populates='usuario',
        uselist=False
    )

    professor = db.relationship(
        'Professor',
        back_populates='usuario',
        uselist=False
    )

    admin = db.relationship(
        'Admins',
        back_populates='usuario',
        uselist=False
    )

    def __repr__(self):
        return f'<Usuario {self.login}>'
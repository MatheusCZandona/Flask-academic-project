from apps.extensions import db

class Aluno(db.Model):

    __tablename__ = 'aluno'
    __table_args__ = {'schema': 'pessoas'}

    matricula = db.Column(
        db.String(10),
        primary_key=True
    )

    nome = db.Column(
        db.String(200),
        nullable=False
    )

    id_curso = db.Column(
        db.Integer,
        db.ForeignKey(
            'conteudo.curso.id_curso'
        ),
        nullable=False
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey(
            'seguranca.usuario.id'
        ),
        unique=True
    )

    usuario = db.relationship(
        'Usuario',
        back_populates='aluno'
    )

    matriculas = db.relationship(
        'AlunoCcr',
        back_populates='aluno'
    )

    def __repr__(self):
        return f'<Aluno {self.nome}>'
from apps.extensions import db


class Curso(db.Model):

    __tablename__ = 'curso'
    __table_args__ = {'schema': 'conteudo'}

    id_curso = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    ) 

    nome = db.Column(
        db.String(30),
        nullable=False
    )

    alunos = db.relationship(
        'Aluno',
        backref='curso'
    )

    professores = db.relationship(
        'Professor',
        backref='curso'
    )

    ccrs = db.relationship(
        'Ccr',
        backref='curso'
    )

    def __repr__(self):
        return f'<Curso {self.nome}>'
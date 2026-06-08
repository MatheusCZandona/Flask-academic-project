from apps.extensions import db

class Ccr(db.Model):

    __tablename__ = 'ccr'
    __table_args__ = {'schema': 'conteudo'}

    id_ccr = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    nome = db.Column(
        db.String(50),
        nullable=False
    )

    id_curso = db.Column(
        db.Integer,
        db.ForeignKey(
            'conteudo.curso.id_curso'
        ),
        nullable=False
    )

    cpf_professor = db.Column(
        db.String(20),
        db.ForeignKey(
            'pessoas.professores.cpf'
        ),
        nullable=False
    )

    professor = db.relationship(
        'Professor',
        back_populates='ccrs'
    )

    matriculas = db.relationship(
        'AlunoCcr',
        back_populates='ccr'
    )

    def __repr__(self):
        return f'<CCR {self.nome}>'
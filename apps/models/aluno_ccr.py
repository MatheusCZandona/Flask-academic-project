from apps.extensions import db

class AlunoCcr(db.Model):

    __tablename__ = 'aluno_ccr'
    __table_args__ = {'schema': 'relacionamento'}

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    matricula_aluno = db.Column(
        db.String(10),
        db.ForeignKey(
            'pessoas.aluno.matricula'
        ),
        nullable=False
    )

    id_ccr = db.Column(
        db.Integer,
        db.ForeignKey(
            'conteudo.ccr.id_ccr'
        ),
        nullable=False
    )

    aluno = db.relationship(
        'Aluno',
        back_populates='matriculas'
    )

    ccr = db.relationship(
        'Ccr',
        back_populates='matriculas'
    )

    def __repr__(self):
        return f'<AlunoCCR {self.id}>'
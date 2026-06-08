from apps.extensions import db

class Professor(db.Model):

    __tablename__ = 'professores'
    __table_args__ = {'schema': 'pessoas'}

    cpf = db.Column(
        db.String(20),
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
        back_populates='professor'
    )

    ccrs = db.relationship(
        'Ccr',
        back_populates='professor'
    )

    def __repr__(self):

        return f'<Professor {self.nome}>'
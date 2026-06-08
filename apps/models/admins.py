from apps.extensions import db

class Admins(db.Model):

    __tablename__ = 'admin'
    __table_args__ = {'schema': 'pessoas'}

    cpf = db.Column(
        db.String(20),
        primary_key=True
    )

    nome = db.Column(
        db.String(200),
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
        back_populates='admin'
    )
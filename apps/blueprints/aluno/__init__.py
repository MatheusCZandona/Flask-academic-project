def init_app(app):
    from .routes import bp_alunos
    app.register_blueprint(bp_alunos, url_prefix='/alunos')
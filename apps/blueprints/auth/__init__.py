from .decorators import role_required
def init_app(app):
    from .routes import bp_auth
    app.register_blueprint(bp_auth, url_prefix='/auth')
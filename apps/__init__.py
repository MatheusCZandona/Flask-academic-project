from flask import Flask
from flask_login import login_required, current_user
from apps.extensions import db, admin, login_manager

def create_server():
    server = Flask(__name__)
    server.secret_key = 'jorge'
    server.config['SECRET_KEY'] = 'jorge'
    server.config['SQLALCHEMY_DATABASE_URI'] = \
        'postgresql://postgres:postgres@localhost:5433/academic'
    server.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(server)
    admin.init_app(server)
    login_manager.init_app(server)
    login_manager.login_view = 'auth.login'

    @server.route('/')
    @login_required
    def home():
        print(current_user.login)
        return 'Carlinhos Cavalos'
    
    with server.app_context():

        from .models import Usuario
        @login_manager.user_loader
        def load_user(user_id):
            usuario = Usuario.query.get(int(user_id))
            if usuario:
                return usuario

            

        from .blueprints import init_aluno, init_admin, init_auth
        init_aluno(server)
        init_admin(server)
        init_auth(server)
        
        db.create_all()


    return server
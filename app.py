from flask import Flask
from models import db, User
from routes import routes
from flask_login import LoginManager

app = Flask(__name__)

# ---- CONFIGURAÇÃO DO SQLITE ----
app.config["SECRET_KEY"] = "chave-secreta-simples"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# ---- INICIALIZA O ORM ----
db.init_app(app)

# ---- LOGIN MANAGER ----
login_manager = LoginManager()
login_manager.login_view = "routes.login"
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ---- REGISTRA AS ROTAS ----
app.register_blueprint(routes)

# ---- CRIA O BANCO DE DADOS ----
with app.app_context():
    db.create_all()

# ---- INICIALIZA ----
if __name__ == "__main__":
    app.run(debug=True)

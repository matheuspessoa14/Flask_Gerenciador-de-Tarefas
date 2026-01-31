# -------- BANCO DE DADOS --------

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

# -------- CRIAR A DATABASE --------
db = SQLAlchemy()

# -------- USUÁRIO --------
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    tasks = db.relationship("Task", backref="user", lazy=True)

# -------- TAREFAS --------
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    completed = db.Column(db.Boolean, default=False)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

from flask import Blueprint, request, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, Task, User

# Blueprint = agrupa todas as rotas do sistema
routes = Blueprint("routes", __name__)


# ---------- AUTENTICAÇÃO - LOGIN & REGISTRO ----------

# Login do usuário
@routes.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if not user:
            flash("Usuário não encontrado", "error")
            return redirect(url_for("routes.login"))

        if not check_password_hash(user.password, password):
            flash("Senha incorreta", "error")
            return redirect(url_for("routes.login"))

        login_user(user)
        flash("Login realizado com sucesso!", "success")
        return redirect(url_for("routes.home"))

    return render_template("login.html")

# Cadastro de novo usuário
@routes.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user_exists = User.query.filter_by(username=username).first() #usuário já existe
        if user_exists:
            flash("Usuário já cadastrado", "error")
            return redirect(url_for("routes.register"))

        hashed_password = generate_password_hash(password)
        user = User(username=username, password=hashed_password)

        db.session.add(user)
        db.session.commit()

        flash("Usuário cadastrado com sucesso!", "success")
        return redirect(url_for("routes.login"))

    return render_template("register.html")

# Logout do usuário
@routes.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("routes.login"))


# ---------- FRONTEND / TAREFAS ----------

# Página inicial (tarefas do usuário logado)
@routes.route("/")
@login_required
def home():
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template("index.html", tasks=tasks)


# Criar nova tarefa
@routes.route("/add", methods=["POST"])
@login_required
def add_task_form():
    title = request.form.get("title")
    description = request.form.get("description")

    if title:
        task = Task(
            title=title,
            description=description,
            completed=False,
            user_id=current_user.id  # tarefa pertence ao usuário
        )
        db.session.add(task)
        db.session.commit()

    return redirect(url_for("routes.home"))


# Formulário de edição da tarefa
@routes.route("/edit/<int:task_id>")
@login_required
def edit_task_form(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=current_user.id
    ).first_or_404()

    return render_template("edit.html", task=task)


# Salvar edição da tarefa
@routes.route("/edit/<int:task_id>", methods=["POST"])
@login_required
def edit_task(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=current_user.id
    ).first_or_404()

    task.title = request.form.get("title")
    task.description = request.form.get("description")
    db.session.commit()

    return redirect(url_for("routes.home"))


# Marcar / desmarcar tarefa como concluída
@routes.route("/complete/<int:task_id>")
@login_required
def complete_task(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=current_user.id
    ).first_or_404()

    task.completed = not task.completed
    db.session.commit()

    return redirect(url_for("routes.home"))


# Excluir tarefa
@routes.route("/delete/<int:task_id>")
@login_required
def delete_task(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(task)
    db.session.commit()

    return redirect(url_for("routes.home"))


# ---------- API / TESTES ----------

# Listar tarefas do usuário (API)
@routes.route("/tasks")
@login_required
def tasks_api():
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    return jsonify([t.to_dict() for t in tasks])


# Teste de conexão com o banco
@routes.route("/test-db")
def test_db():
    tasks = Task.query.all()
    return {
        "total": len(tasks),
        "tasks": [t.to_dict() for t in tasks]
    }

from flask import Flask, request, jsonify, session, g
from flask_migrate import Migrate
from functools import wraps

from config import Config
from extensions import db, bcrypt


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    bcrypt.init_app(app)

    import models

    Migrate(app, db)

    return app


app = create_app()

from models import User, Task


# PROTECT ROUTES
def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        user_id = session.get("user_id")

        if not user_id:
            return jsonify({"errors": "Please log in first"}), 401

        user = db.session.get(User, user_id)

        if not user:
            session.pop("user_id", None)
            return jsonify({"errors": "Please log in first"}), 401

        g.current_user = user
        return function(*args, **kwargs)

    return wrapper


# SIGNUP
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True) or {}

    username = data.get("username")
    password = data.get("password")
    password_confirmation = data.get("password_confirmation")

    if not username or not password:
        return jsonify({"errors": "Username and password are required"}), 400
    if password != password_confirmation:({"errors": ["Passwords do not match"]}), 400


    if User.query.filter_by(username=username).first():
        return jsonify({"errors": "Username already exists"}), 409

    user = User(username=username)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    session["user_id"] = user.id

    return jsonify({
        "id": user.id,
        "username": user.username
    }), 201


# LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username).first()

    if user and password and user.check_password(password):
        session["user_id"] = user.id

        return jsonify({
            "id": user.id,
            "username": user.username
        }), 200

    return jsonify({"errors": "Invalid username or password"}), 401


# LOGOUT
@app.route("/logout", methods=["DELETE", "POST"])
def logout():
    session.pop("user_id", None)
    return "", 204


# CHECK SESSION
@app.route("/check_session", methods=["GET"])
def check_session():
    user_id = session.get("user_id")
    user = db.session.get(User, user_id) if user_id else None

    if user:
        return jsonify({
            "id": user.id,
            "username": user.username
        }), 200

    return jsonify({"errors": "Not logged in"}), 401


# CREATE TASK
@app.route("/tasks", methods=["POST"])
@login_required
def create_task():
    data = request.get_json(silent=True) or {}

    title = data.get("title")

    if not title:
        return jsonify({"errors": "Task title is required"}), 400

    task = Task(
        title=title,
        description=data.get("description"),
        completed=False,
        user_id=g.current_user.id
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "user_id": task.user_id
    }), 201


# VIEW TASKS (PAGINATED)
@app.route("/tasks", methods=["GET"])
@login_required
def get_tasks():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)

    if page < 1 or per_page < 1 or per_page > 100:
        return jsonify({"errors": "Invalid pagination values"}), 400

    query = Task.query.filter_by(user_id=g.current_user.id)

    total = query.count()

    tasks = query.order_by(Task.id).offset(
        (page - 1) * per_page
    ).limit(per_page).all()

    return jsonify({
        "tasks": [
            {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "user_id": task.user_id
            }
            for task in tasks
        ],
        "page": page,
        "per_page": per_page,
        "total": total
    }), 200


# UPDATE TASK
@app.route("/tasks/<int:task_id>", methods=["PATCH"])
@login_required
def update_task(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=g.current_user.id
    ).first()

    if not task:
        return jsonify({"errors": "Task not found"}), 404

    data = request.get_json(silent=True) or {}

    if "title" in data:
        if not data["title"]:
            return jsonify({"errors": "Title cannot be empty"}), 400
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return jsonify({"errors": "Completed must be true or false"}), 400
        task.completed = data["completed"]

    db.session.commit()

    return jsonify({
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "user_id": task.user_id
    }), 200


# DELETE TASK
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
@login_required
def delete_task(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=g.current_user.id
    ).first()

    if not task:
        return jsonify({"errors": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return "", 204


if __name__ == "__main__":
    app.run(port=5555, debug=True)

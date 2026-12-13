from faker import Faker

from app import app
from extensions import db
from models import User, Task

fake = Faker()


with app.app_context():
    # Clear old sample data
    Task.query.delete()
    User.query.delete()

    # Create sample users
    users = []

    for i in range(5):
        user = User(username=fake.unique.user_name())
        user.set_password("password123")

        db.session.add(user)
        users.append(user)

    db.session.commit()

    # Create study tasks for each user
    for user in users:
        for i in range(3):
            task = Task(
                title=fake.sentence(nb_words=4),
                description=fake.text(max_nb_chars=100),
                completed=fake.boolean(),
                user_id=user.id
            )

            db.session.add(task)

    db.session.commit()

    print("Sample users and tasks created successfully!")

# StudyTrack API

## Description
StudyTrack is a student productivity application API.
It allows users to register, log in and manage their
personal study tasks.

## Features
- User registration
- User login and logout
- Session authentication
- Password hashing
- Create study tasks
- View study tasks
- Update study tasks
- Delete study tasks
- Protected routes
- Task pagination

## Technologies Used
- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Bcrypt
- SQLite

## Installation

1. Clone the repository.
2. Navigate into the backend folder.
3. Install dependencies:

   pipenv install

## Database Setup

Run the following commands:

    pipenv run flask --app app db upgrade

## Seed the Database

    pipenv run python seed.py

## Run the Application

    pipenv run python app.py

The application runs at:

    http://127.0.0.1:5555

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /signup | Register a user |
| POST | /login | Log in |
| DELETE | /logout | Log out |
| GET | /check_session | Check login status |
| POST | /tasks | Create a task |
| GET | /tasks | View tasks |
| PATCH | /tasks/<id> | Update a task |
| DELETE | /tasks/<id> | Delete a task |

## Authentication

The API uses Flask sessions to manage logged-in users.
Passwords are securely hashed using Flask-Bcrypt.

## Author
Brigit Kihumba, 2026
import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "studytrack-secret-key")
    SQLALCHEMY_DATABASE_URI = "sqlite:///studytrack.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

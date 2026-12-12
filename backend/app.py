from flask import Flask
from flask_migrate import Migrate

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

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask import Flask
from config import Config

db = SQLAlchemy()
migrate = Migrate()

def init_db(app: Flask):
    app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        from models import Note

        db.create_all()
        db.session.commit()
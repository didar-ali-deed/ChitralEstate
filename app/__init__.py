import os
from pathlib import Path
from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "info"

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object("config.Config")
    if test_config:
        app.config.update(test_config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)
    login_manager.init_app(app)

    from app.models import User, Property
    from app.auth import auth_bp
    from app.properties import properties_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(properties_bp)

    @app.get("/health")
    def health():
        return {"status": "ok", "application": "ChitralEstate"}

    with app.app_context():
        db.create_all()
    return app

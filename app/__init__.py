from flask import Flask
from app.extensions import db

def create_app():
    app = Flask(__name__)

    # Basic configuration
    
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///hostel.db"

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "dev-secret-key"

    # Initialize extensions. Connects flask to db 
    db.init_app(app)

    return app
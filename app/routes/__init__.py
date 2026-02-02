from flask import Blueprint
from .student_routes import student_routes
from .admin_routes import admin_routes
from .auth_routes import auth_routes

def register_routes(app):
    app.register_blueprint(student_routes)
    app.register_blueprint(admin_routes)
    app.register_blueprint(auth_routes)
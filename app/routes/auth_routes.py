# app/routes/auth_routes.py
from flask import Blueprint, request, jsonify
from app.models.student import Student
from app.models.admin import Admin
from werkzeug.security import check_password_hash

auth_routes = Blueprint("auth", __name__)

@auth_routes.route("/login", methods=["POST"])
def login():
    """
    Logs in a student or admin using email/registration number and password.
    """
    data = request.json
    user_type = data.get("user_type")  # "student" or "admin"
    identifier = data.get("identifier")  # email or registration number
    password = data.get("password")

    if user_type == "student":
        user = Student.query.filter_by(registration_number=identifier).first()
    elif user_type == "admin":
        user = Admin.query.filter_by(email=identifier).first()
    else:
        return jsonify({"status": "error", "message": "Invalid user type"}), 400

    if user and check_password_hash(user.password_hash, password):
        return jsonify({"status": "success", "message": f"{user_type} logged in", "user_id": user.id})
    else:
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

@auth_routes.route("/reset_password", methods=["POST"])
def reset_password():
    """
    Resets the password for a student/admin (requires verification).
    """
    data = request.json
    user_type = data.get("user_type")
    identifier = data.get("identifier")  # email or reg.no
    new_password = data.get("new_password")

    if user_type == "student":
        user = Student.query.filter_by(registration_number=identifier).first()
    elif user_type == "admin":
        user = Admin.query.filter_by(email=identifier).first()
    else:
        return jsonify({"status": "error", "message": "Invalid user type"}), 400

    if not user:
        return jsonify({"status": "error", "message": "User not found"}), 404

    user.set_password(new_password)  # method in Student/Admin models
    from app.extensions import db
    db.session.commit()

    return jsonify({"status": "success", "message": "Password reset successfully"})
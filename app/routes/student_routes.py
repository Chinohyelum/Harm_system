# app/routes/student_routes.py
from flask import Blueprint, request, jsonify
from app.models.student import Student
from app.models.bunk import Bunk
from app.services.booking_service import BookingService
from app.services.swap_service import SwapService
from app.services.cancellation_service import CancellationService
from app.services.notification_service import NotificationService

student_routes = Blueprint("student_routes", __name__)

@student_routes.route("/book_bunk", methods=["POST"])
def book_bunk():
    student_id = request.json.get("student_id")
    bunk_id = request.json.get("bunk_id")

    student = Student.query.get(student_id)
    bunk = Bunk.query.get(bunk_id)

    try:
        result = BookingService.book_bunk(student, bunk)
        return jsonify({"status": "success", "message": result})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

@student_routes.route("/request_swap", methods=["POST"])
def request_swap():
    requester_id = request.json.get("requester_id")
    target_id = request.json.get("target_id")

    requester = Student.query.get(requester_id)
    target = Student.query.get(target_id)

    try:
        swap_request = SwapService.request_swap(requester, target)
        return jsonify({"status": "success", "swap_request_id": swap_request.id})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

@student_routes.route("/accept_swap", methods=["POST"])
def accept_swap():
    target_id = request.json.get("target_id")
    swap_id = request.json.get("swap_id")

    target = Student.query.get(target_id)
    swap_request = SwapService.get_swap_request(swap_id)

    try:
        SwapService.accept_swap(target, swap_request)
        return jsonify({"status": "success", "message": "Swap accepted"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

@student_routes.route("/request_cancellation", methods=["POST"])
def request_cancellation():
    student_id = request.json.get("student_id")
    student = Student.query.get(student_id)

    try:
        cancel_request = CancellationService.request_cancellation(student)
        return jsonify({"status": "success", "cancel_request_id": cancel_request.id})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

@student_routes.route("/hostel_card/<int:student_id>", methods=["GET"])
def hostel_card(student_id):
    student = Student.query.get(student_id)
    try:
        card_info = student.generate_hostel_card()
        return jsonify({"status": "success", "hostel_card": card_info})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

# app/routes/admin_routes.py
from flask import Blueprint, request, jsonify
from app.models.admin import Admin
from app.services.swap_service import SwapService
from app.services.cancellation_service import CancellationService

admin_routes = Blueprint("admin_routes", __name__)

@admin_routes.route("/approve_swap", methods=["POST"])
def approve_swap():
    admin_id = request.json.get("admin_id")
    swap_id = request.json.get("swap_id")

    admin = Admin.query.get(admin_id)
    swap_request = SwapService.get_swap_request(swap_id)

    try:
        SwapService.approve_swap(admin, swap_request)
        return jsonify({"status": "success", "message": "Swap approved"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

@admin_routes.route("/approve_cancellation", methods=["POST"])
def approve_cancellation():
    admin_id = request.json.get("admin_id")
    cancel_id = request.json.get("cancel_id")

    admin = Admin.query.get(admin_id)
    cancel_request = CancellationService.get_request(cancel_id)

    try:
        CancellationService.approve_cancellation(admin, cancel_request)
        return jsonify({"status": "success", "message": "Cancellation approved"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

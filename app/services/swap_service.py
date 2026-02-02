from datetime import datetime
from app.extensions import db
from app.models.student import Student
from app.models.bunk import Bunk
from app.models.room_swap_request import RoomSwapRequest
from app.services.notification_service import NotificationService


class SwapService:
    """
    Handles student room swap requests, approvals, and notifications.
    """

    @staticmethod
    def request_swap(requester: Student, target: Student):
        """
        Create a swap request from requester to target student.
        """
        if requester.id == target.id:
            raise ValueError("Cannot swap with yourself.")

        # Check if both students have a bunk
        if not requester.bunk_id or not target.bunk_id:
            raise ValueError("Both students must have assigned bunks.")

        # Create the swap request
        swap_request = RoomSwapRequest(
            requester_id=requester.id,
            target_student_id=target.id,
            status="Pending",
            admin_approved=False,
            request_date=datetime.now()
        )

        db.session.add(swap_request)
        db.session.commit()

        # Notify the target student
        NotificationService.send_to_student(
            target,
            f"{requester.name} has requested to swap bunks with you."
        )

        return swap_request

    @staticmethod
    def accept_swap(target: Student, swap_request: RoomSwapRequest):
        """
        Target student accepts the swap.
        """
        if swap_request.target_student_id != target.id:
            raise ValueError("This swap request is not for this student.")

        swap_request.status = "Accepted"
        db.session.commit()

        # Notify the requester
        requester = Student.query.get(swap_request.requester_id)
        NotificationService.send_to_student(
            requester,
            f"{target.name} has accepted your swap request."
        )

        return swap_request

    @staticmethod
    def approve_swap(admin, swap_request: RoomSwapRequest):
        """
        Admin approves the swap and executes it.
        """
        if swap_request.status != "Accepted":
            raise ValueError("Swap must be accepted by both students first.")

        if swap_request.admin_approved:
            raise ValueError("Swap has already been approved.")

        # Swap bunks
        requester = Student.query.get(swap_request.requester_id)
        target = Student.query.get(swap_request.target_student_id)

        requester_bunk = requester.bunk
        target_bunk = target.bunk

        # Swap bunk assignments
        requester.bunk = target_bunk
        target.bunk = requester_bunk

        # Mark as admin approved
        swap_request.admin_approved = True
        db.session.commit()

        # Notify both students
        NotificationService.send_to_student(
            requester,
            f"Your swap with {target.name} has been approved by admin."
        )
        NotificationService.send_to_student(
            target,
            f"Your swap with {requester.name} has been approved by admin."
        )

        return swap_request
    
    @staticmethod
    def get_swap_request(swap_id: int):
        swap_request = RoomSwapRequest.query.get(swap_id)
        if not swap_request:
            raise ValueError(f"Swap request with ID {swap_id} not found.")
        return swap_request
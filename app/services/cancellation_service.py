from datetime import datetime
from app.extensions import db
from app.models.student import Student
from app.models.bunk import Bunk
from app.models.cancellation_request import CancellationRequest
from app.services.notification_service import NotificationService


class CancellationService:
    """
    Handles student room/bunk cancellation requests and approvals.
    """

    @staticmethod
    def request_cancellation(student: Student):
        """
        Student requests to cancel their bunk.
        """
        if not student.bunk_id:
            raise ValueError("You do not have a bunk to cancel.")

        # Create cancellation request
        cancel_request = CancellationRequest(
            student_id=student.id,
            status="Pending",
            request_date=datetime.now()
        )

        db.session.add(cancel_request)
        db.session.commit()

        # Notify student (optional: admin notification could be added)
        NotificationService.send_to_student(
            student,
            "Your cancellation request has been submitted and is awaiting admin approval."
        )

        return cancel_request

    @staticmethod
    def approve_cancellation(admin, cancel_request: CancellationRequest):
        """
        Admin approves the cancellation.
        """
        if cancel_request.status != "Pending":
            raise ValueError("Cancellation request already processed.")

        # Get student and bunk
        student = Student.query.get(cancel_request.student_id)
        bunk = student.bunk

        if bunk:
            # Free the bunk
            bunk.free_bunk()

        # Mark request as approved
        cancel_request.status = "Approved"
        cancel_request.approved_by_admin = True
        cancel_request.approval_date = datetime.now()

        db.session.commit()

        # Notify student
        NotificationService.send_to_student(
            student,
            "Your bunk cancellation has been approved by the admin."
        )

        return cancel_request
    
    @staticmethod
    def get_request(cancel_id: int):
        cancel_request = CancellationRequest.query.get(cancel_id)
        if not cancel_request:
            raise ValueError(f"Cancellation request with ID {cancel_id} not found.")
        return cancel_request
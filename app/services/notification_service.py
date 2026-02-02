from datetime import datetime
from app.extensions import db
from app.models.student import Student
from app.models.notification import Notification


class NotificationService:
    """
    Handles sending notifications to students.
    Stores notifications in the database.
    """

    @staticmethod
    def send_to_student(student: Student, message: str):
        """
        Creates and stores a notification for a student.
        """
        if not student:
            raise ValueError("Invalid student.")

        notification = Notification(
            student_id=student.id,
            message=message,
            is_read=False,
            created_at=datetime.now()
        )

        db.session.add(notification)
        db.session.commit()

        return notification

    @staticmethod
    def mark_as_read(notification: Notification):
        """
        Marks a notification as read.
        """
        notification.is_read = True
        db.session.commit()
        return notification

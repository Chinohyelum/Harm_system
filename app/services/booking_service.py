from app.models.student import Student
from app.models.bunk import Bunk
from app.models.room import Room
from app.models.hostel import Hostel
from app.extensions import db


class BookingService:
    """
    Handles room/bunk booking for students.
    """

    @staticmethod
    def book_bunk(student: Student, bunk: Bunk):
        """
        Books a bunk for a student.
        Checks availability and payment.
        """

        # Check if student already has a bunk
        if student.bunk_id:
            raise ValueError("You have already booked a bunk.")

        # Check if bunk is occupied
        if bunk.is_occupied():
            raise ValueError("Bunk is already occupied.")

        # Check payment (this assumes a method exists: student.can_book())
        if not hasattr(student, "can_book") or not student.can_book():
            raise ValueError("Payment not verified. Cannot book.")

        # Assign bunk
        bunk.assign_student(student)

        # Commit changes to DB
        db.session.add(student)
        db.session.add(bunk)
        db.session.commit()

        return f"Booking successful: {student.name} -> Bunk {bunk.bunk_no}"
    
    if not Student.can_book():
        raise ValueError("Payment not verified. Cannot book.")
from app.extensions import db
from werkzeug.security import generate_password_hash, check_password_hash
from app.services.payment_service import PaymentService


class Student(db.Model):
    __tablename__ = "students"

    # ATTRIBUTES (DATABASE COLUMNS)
    id = db.Column(db.Integer, primary_key=True)
    registration_number = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    department = db.Column(db.String(100), nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    bunk_id = db.Column(db.Integer, db.ForeignKey("bunks.id"), nullable=True)
    room_id = db.Column(db.Integer, db.ForeignKey("rooms.id"), nullable=True)



    # BEHAVIORS (METHODS)
    def set_password(self, password):
        """Hash and store password"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<Student {self.registration_number}>"
    
    from app.services.payment_service import PaymentService

    def can_book(self):
        """
        Check if student is eligible to book a bunk.
        """
        return PaymentService.can_book(self)

    

    # To generate hostel card

    def generate_hostel_card(self):
        """
        Returns a dict with all info needed for hostel card
        """
        if not self.bunk_id:
            raise ValueError("No bunk assigned yet")

        bunk = self.bunk
        room = bunk.room
        hostel = room.hostel

        card = {
            "student_name": self.name,
            "registration_number": self.registration_number,
            "hostel_name": hostel.name,
            "room_number": room.room_no,
            "bunk_number": bunk.bunk_no,
            "roommates": [s.name for s in room.students if s.id != self.id]
        }

        return card

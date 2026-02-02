from app.extensions import db
from app.models.student import Student


class Bunk(db.Model):
    __tablename__ = "bunks"  # Name of the table in the database

    # ---------- ATTRIBUTES ----------
    id = db.Column(db.Integer, primary_key=True)  # Unique ID for each bunk
    bunk_no = db.Column(db.String(10), nullable=False)  # Bunk number, e.g., "A1", "B2"
    room_id = db.Column(db.Integer, db.ForeignKey("rooms.id"), nullable=False)  # The room this bunk belongs to

    # Relationship: one bunk can have at most one student
    student = db.relationship("Student", backref="bunk", uselist=False)

    # ---------- BEHAVIORS ----------
    def assign_student(self, student):
        """Assign a student to this bunk if it's free"""
        if self.student:
            raise ValueError("Bunk is already occupied")
        student.bunk_id = self.id
        self.student = student

    def free_bunk(self):
        """Free the bunk when a student leaves"""
        if self.student:
            self.student.bunk_id = None
            self.student = None

    def is_occupied(self):
        """Check if bunk is occupied"""
        return self.student is not None

    def __repr__(self):
        return f"<Bunk {self.bunk_no} in Room {self.room_id}>"

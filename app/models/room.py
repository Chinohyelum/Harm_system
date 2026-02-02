from app.extensions import db


class Room(db.Model):
    __tablename__ = "rooms"

    id = db.Column(db.Integer, primary_key=True)
    room_no = db.Column(db.String(10), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)

    hostel_id = db.Column(db.Integer, db.ForeignKey("hostels.id"), nullable=False)

    # relationship defined from Student side
    students = db.relationship("Student", backref="room", lazy=True)

    # ---------- BEHAVIORS ----------
    def is_full(self):
        return len(self.students) >= self.capacity

    def add_student(self, student):
        if self.is_full():
            raise ValueError("Room is already full")
        student.room_id = self.id

    def remove_student(self, student):
        student.room_id = None

    def list_occupants(self):
        return self.students

    def __repr__(self):
        return f"<Room {self.room_no}>"
    
bunks = db.relationship("Bunk", backref="room", lazy=True)


from app.extensions import db


class RoomSwapRequest(db.Model):
    __tablename__ = "room_swap_requests"

    id = db.Column(db.Integer, primary_key=True)
    requester_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    target_student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    status = db.Column(db.String(20), default="Pending")  # Pending / Accepted / Rejected
    admin_approved = db.Column(db.Boolean, default=False)
    request_date = db.Column(db.DateTime, nullable=False)

    def __repr__(self):
        return f"<SwapRequest {self.id}: {self.requester_id} -> {self.target_student_id}>"

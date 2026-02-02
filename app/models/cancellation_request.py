from app.extensions import db


class CancellationRequest(db.Model):
    __tablename__ = "cancellation_requests"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    status = db.Column(db.String(20), default="Pending")  # Pending / Approved / Rejected
    request_date = db.Column(db.DateTime, nullable=False)
    approved_by_admin = db.Column(db.Boolean, default=False)
    approval_date = db.Column(db.DateTime, nullable=True)

    student = db.relationship("Student", backref="cancellation_requests")

    def __repr__(self):
        return f"<CancellationRequest {self.id} for Student {self.student_id}>"

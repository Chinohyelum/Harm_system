from app.extensions import db


class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, nullable=False)

    # Relationship to student (optional)
    student = db.relationship("Student", backref="notifications")

    def __repr__(self):
        return f"<Notification to Student {self.student_id}: {self.message[:20]}...>"

from app.extensions import db


class Hostel(db.Model):
    __tablename__ = "hostels"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.String(10), nullable=False)  # male / female

    rooms = db.relationship("Room", backref="hostel", lazy=True)

    # ---------- BEHAVIORS ----------
    def get_available_rooms(self):
        return [room for room in self.rooms if not room.is_full()]

    def __repr__(self):
        return f"<Hostel {self.name}>"

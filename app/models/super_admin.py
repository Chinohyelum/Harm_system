from app.models.admin import Admin


class SuperAdmin(Admin):
    __mapper_args__ = {
        "polymorphic_identity": "super_admin"
    }

    def __repr__(self):
        return f"<SuperAdmin {self.email}>"

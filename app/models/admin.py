from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.extensions import db


# =====================================
# Admin Model
# =====================================

class Admin(db.Model):

    __tablename__ = "admins"


    # =================================
    # Columns
    # =================================

    admin_id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


    # =================================
    # Relationships
    # =================================

    polls = db.relationship(

        "Poll",

        backref="admin",

        lazy=True
    )


    # =================================
    # Password Methods
    # =================================

    def set_password(

        self,

        password
    ):

        self.password_hash = (
            generate_password_hash(password)
        )


    def check_password(

        self,

        password
    ):

        return check_password_hash(

            self.password_hash,

            password
        )


    # =================================
    # Convert To Dictionary
    # =================================

    def to_dict(self):

        return {

            "admin_id": self.admin_id,

            "username": self.username,

            "created_at": (
                self.created_at
            )
        }
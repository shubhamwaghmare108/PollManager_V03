from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.extensions import db


# =====================================
# Voter Model
# =====================================

class Voter(db.Model):

    __tablename__ = "voters"


    # =================================
    # Columns
    # =================================

    voter_id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    password_change_required = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


    # =================================
    # Relationships
    # =================================

    poll_voters = db.relationship(

        "PollVoter",

        backref="voter",

        lazy=True,

        cascade="all, delete-orphan"
    )

    votes = db.relationship(

        "Vote",

        backref="voter",

        lazy=True,

        cascade="all, delete-orphan"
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

            "voter_id": self.voter_id,

            "name": self.name,

            "email": self.email,

            "created_at": (
                self.created_at
            )
        }
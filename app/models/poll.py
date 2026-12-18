from app.extensions import db


# =====================================
# Poll Model
# =====================================

class Poll(db.Model):

    __tablename__ = "polls"


    # =================================
    # Columns
    # =================================

    poll_id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="CREATED"
    )

    result_declared = db.Column(
        db.Boolean,
        default=False
    )

    created_by = db.Column(
        db.Integer,
        db.ForeignKey(
            "admins.admin_id"
        ),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


    # =================================
    # Relationships
    # =================================

    candidates = db.relationship(

        "Candidate",

        backref="poll",

        lazy=True,

        cascade="all, delete-orphan"
    )

    poll_voters = db.relationship(

        "PollVoter",

        backref="poll",

        lazy=True,

        cascade="all, delete-orphan"
    )

    votes = db.relationship(

        "Vote",

        backref="poll",

        lazy=True,

        cascade="all, delete-orphan"
    )

    parties = db.relationship(

        "Party",

        backref="poll",

        lazy=True,

        cascade="all, delete-orphan"
    )


    # =================================
    # Convert To Dictionary
    # =================================

    def to_dict(self):

        return {

            "poll_id": self.poll_id,

            "title": self.title,

            "description": self.description,

            "status": self.status,

            "result_declared": (
                self.result_declared
            ),

            "created_by": self.created_by,

            "created_at": (
                self.created_at
            )
        }
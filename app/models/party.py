from app.extensions import db


# =====================================
# Party Model
# =====================================

class Party(db.Model):

    __tablename__ = "parties"


    # =================================
    # Unique Constraints
    # =================================

    __table_args__ = (

        db.UniqueConstraint(

            "poll_id",

            "party_name",

            name="unique_party_per_poll"
        ),

    )


    # =================================
    # Columns
    # =================================

    party_id = db.Column(
        db.Integer,
        primary_key=True
    )

    poll_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "polls.poll_id"
        ),
        nullable=False
    )

    party_name = db.Column(
        db.String(100),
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

        backref="party",

        lazy=True
    )


    # =================================
    # Convert To Dictionary
    # =================================

    def to_dict(self):

        return {

            "party_id": self.party_id,

            "poll_id": self.poll_id,

            "party_name": self.party_name,

            "created_at": (
                self.created_at
            )
        }
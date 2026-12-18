from app.extensions import db


# =====================================
# Candidate Model
# =====================================

class Candidate(db.Model):

    __tablename__ = "candidates"


    # =================================
    # Unique Constraints
    # =================================

    __table_args__ = (

        db.UniqueConstraint(

            "poll_id",

            "candidate_name",

            name="unique_candidate_per_poll"
        ),

    )


    # =================================
    # Columns
    # =================================

    candidate_id = db.Column(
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

    party_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "parties.party_id"
        ),
        nullable=False
    )

    candidate_name = db.Column(
        db.String(100),
        nullable=False
    )

    manifesto = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


    # =================================
    # Relationships
    # =================================

    votes = db.relationship(

        "Vote",

        backref="candidate",

        lazy=True
    )


    # =================================
    # Convert To Dictionary
    # =================================

    def to_dict(self):

        return {

            "candidate_id": self.candidate_id,

            "poll_id": self.poll_id,

            "party_id": self.party_id,

            "candidate_name": (
                self.candidate_name
            ),

            "party_name": (
                self.party.party_name if self.party else None
            ),

            "manifesto": self.manifesto,

            "created_at": (
                self.created_at
            )
        }
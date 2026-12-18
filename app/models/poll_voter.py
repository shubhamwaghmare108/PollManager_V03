from app.extensions import db


# =====================================
# Poll Voter Mapping Model
# =====================================

class PollVoter(db.Model):

    __tablename__ = "poll_voters"


    # =================================
    # Unique Constraints
    # =====================================

    __table_args__ = (

        db.UniqueConstraint(

            "poll_id",

            "voter_id",

            name="unique_voter_per_poll"
        ),

    )


    # =================================
    # Columns
    # =================================

    id = db.Column(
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

    voter_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "voters.voter_id"
        ),
        nullable=False
    )

    has_voted = db.Column(
        db.Boolean,
        default=False
    )

    added_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


    # =================================
    # Convert To Dictionary
    # =================================

    def to_dict(self):

        return {

            "id": self.id,

            "poll_id": self.poll_id,

            "voter_id": self.voter_id,

            "has_voted": self.has_voted,

            "added_at": self.added_at
        }
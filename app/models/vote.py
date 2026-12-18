from app.extensions import db


# =====================================
# Vote Model
# =====================================

class Vote(db.Model):

    __tablename__ = "votes"


    # =================================
    # Unique Constraints
    # =====================================

    __table_args__ = (

        db.UniqueConstraint(

            "poll_id",

            "voter_id",

            name="unique_vote_per_poll"
        ),

    )


    # =================================
    # Columns
    # =================================

    vote_id = db.Column(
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

    candidate_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "candidates.candidate_id"
        ),
        nullable=False
    )

    voted_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


    # =================================
    # Convert To Dictionary
    # =================================

    def to_dict(self):

        return {

            "vote_id": self.vote_id,

            "poll_id": self.poll_id,

            "voter_id": self.voter_id,

            "candidate_id": (
                self.candidate_id
            ),

            "voted_at": self.voted_at
        }
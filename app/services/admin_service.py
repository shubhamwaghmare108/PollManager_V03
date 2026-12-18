import csv
import io

from flask_jwt_extended import (
    get_jwt_identity
)

from app.extensions import db

from app.models.poll import (
    Poll
)

from app.models.party import (
    Party
)

from app.models.candidate import (
    Candidate
)

from app.models.voter import (
    Voter
)

from app.models.poll_voter import (
    PollVoter
)

from app.models.vote import (
    Vote
)

from app.errors.exceptions import (
    ValidationError,
    NotFoundError
)

from app.validators.validators import (
    validate_required,
    validate_email,
    validate_password,
    validate_csv_file
)

from app.utils.logger import (
    logger
)

from app.utils.helpers import (
    generate_random_password
)

from app.services.mail_service import (
    MailService
)


# =====================================
# Admin Service
# =====================================

class AdminService:


    # =================================
    # Create Poll
    # =================================

    @staticmethod
    def create_poll(data):

        title = data.get("title")

        description = data.get(
            "description"
        )


        # =============================
        # Validation
        # =============================

        validate_required(
            title,
            "Poll title"
        )


        # =============================
        # Create Poll
        # =============================

        admin_id = get_jwt_identity()


        poll = Poll(

            title=title,

            description=description,

            created_by=admin_id
        )


        db.session.add(poll)

        db.session.commit()


        logger.info(
            f"Poll created: {title}"
        )


        return poll.to_dict()


    # =================================
    # Add Party
    # =================================

    @staticmethod
    def add_party(

        poll_id,

        data
    ):

        party_name = data.get(
            "party_name"
        )


        validate_required(
            party_name,
            "Party name"
        )


        poll = db.session.get(
            Poll,
            poll_id
        )


        if not poll:

            raise NotFoundError(
                "Poll not found"
            )


        if poll.result_declared:

            raise ValidationError(
                "Cannot add party after result is declared"
            )


        existing_party = Party.query.filter_by(

            poll_id=poll_id,

            party_name=party_name

        ).first()


        if existing_party:

            raise ValidationError(
                "Party already exists"
            )


        party = Party(

            poll_id=poll_id,

            party_name=party_name
        )


        db.session.add(party)

        db.session.commit()


        logger.info(
            f"Party added: {party_name}"
        )


        return party.to_dict()


    # =================================
    # Add Candidate
    # =================================

    @staticmethod
    def add_candidate(

        poll_id,

        data
    ):

        candidate_name = data.get(
            "candidate_name"
        )

        party_id = data.get(
            "party_id"
        )

        manifesto = data.get(
            "manifesto"
        )


        # =============================
        # Validation
        # =============================

        validate_required(
            candidate_name,
            "Candidate name"
        )

        validate_required(
            party_id,
            "Party ID"
        )


        poll = db.session.get(
            Poll,
            poll_id
        )


        if not poll:

            raise NotFoundError(
                "Poll not found"
            )


        if poll.result_declared:

            raise ValidationError(
                "Cannot add candidate after result is declared"
            )


        party = Party.query.filter_by(

            party_id=party_id,

            poll_id=poll_id

        ).first()


        if not party:

            raise ValidationError(
                "Invalid party"
            )


        existing_candidate = (
            Candidate.query.filter_by(

                poll_id=poll_id,

                candidate_name=(
                    candidate_name
                )

            ).first()
        )


        if existing_candidate:

            raise ValidationError(
                "Candidate already exists"
            )


        candidate = Candidate(

            poll_id=poll_id,

            party_id=party_id,

            candidate_name=(
                candidate_name
            ),

            manifesto=manifesto
        )


        db.session.add(candidate)

        db.session.commit()


        logger.info(
            f"Candidate added: "
            f"{candidate_name}"
        )


        return candidate.to_dict()


    # =================================
    # Upload Voters CSV
    # =================================

    @staticmethod
    def upload_voters_csv(

        poll_id,

        file
    ):
        
        if not file:

            raise ValidationError(
                "No file provided"
            )

        
        poll = db.session.get(
            Poll,
            poll_id
        )


        if not poll:

            raise NotFoundError(
                "Poll not found"
            )


        if poll.result_declared:

            raise ValidationError(
                "Cannot upload voters after result is declared"
            )


        validate_csv_file(
            file.filename
        )


        stream = io.StringIO(

            file.stream.read().decode(
                "UTF8"
            )
        )


        reader = csv.DictReader(
            stream
        )


        inserted = 0

        skipped = 0

        email_sent = 0

        email_failed = 0

        mail_queue = []


        for row in reader:

            name = row.get("name")

            email = row.get("email")


            try:

                validate_required(
                    name,
                    "Name"
                )

                validate_required(
                    email,
                    "Email"
                )

                validate_email(email)


                # =====================
                # Generate Password
                # =====================

                password = generate_random_password()


                # =====================
                # Existing Voter
                # =====================

                voter = Voter.query.filter_by(
                    email=email
                ).first()


                # =====================
                # Duplicate Poll Check
                # =====================

                if voter:

                    existing_poll_voter = (
                        PollVoter.query.filter_by(

                            poll_id=poll_id,

                            voter_id=(
                                voter.voter_id
                            )

                        ).first()
                    )


                    if existing_poll_voter:

                        skipped += 1

                        continue


                    voter.name = name

                    voter.set_password(
                        password
                    )

                    voter.password_change_required = True

                else:

                    voter = Voter(

                        name=name,

                        email=email,

                        password_change_required=True
                    )

                    voter.set_password(
                        password
                    )

                    db.session.add(voter)

                    db.session.flush()


                # =====================
                # Create Poll Voter
                # =====================

                poll_voter = PollVoter(

                    poll_id=poll_id,

                    voter_id=(
                        voter.voter_id
                    )
                )


                db.session.add(
                    poll_voter
                )

                mail_queue.append(
                    (
                        voter,
                        password
                    )
                )

                inserted += 1


            except Exception as e:

                skipped += 1

                logger.warning(
                    f"Error processing row: {str(e)}"
                )

                db.session.rollback()


        try:

            db.session.commit()

        except Exception as e:

            logger.error(
                f"Error committing voters: {str(e)}"
            )

            db.session.rollback()

            raise ValidationError(
                "Failed to upload voters"
            )


        for voter, password in mail_queue:

            if MailService.send_voter_password_mail(
                voter,
                password,
                poll
            ):

                email_sent += 1

            else:

                email_failed += 1


        logger.info(
            f"Voters uploaded "
            f"to poll {poll_id}"
        )


        return {

            "inserted": inserted,

            "skipped": skipped,

            "email_sent": email_sent,

            "email_failed": email_failed
        }


    # =================================
    # Start Poll
    # =================================

    @staticmethod
    def start_poll(poll_id):

        poll = db.session.get(
            Poll,
            poll_id
        )


        if not poll:

            raise NotFoundError(
                "Poll not found"
            )


        if poll.status != "CREATED":

            raise ValidationError(
                "Poll cannot be started"
            )


        candidate_count = (
            Candidate.query.filter_by(
                poll_id=poll_id
            ).count()
        )


        if candidate_count == 0:

            raise ValidationError(
                "Add candidates first"
            )


        poll.status = "ACTIVE"


        db.session.commit()


        logger.info(
            f"Poll started: {poll_id}"
        )


        return {

            "message": (
                "Poll started"
            )
        }


    # =================================
    # Stop Poll
    # =================================

    @staticmethod
    def stop_poll(poll_id):

        poll = db.session.get(
            Poll,
            poll_id
        )


        if not poll:

            raise NotFoundError(
                "Poll not found"
            )


        if poll.status != "ACTIVE":

            raise ValidationError(
                "Poll is not active"
            )


        poll.status = "CLOSED"


        db.session.commit()


        logger.info(
            f"Poll stopped: {poll_id}"
        )


        return {

            "message": (
                "Poll stopped"
            )
        }


    # =================================
    # Declare Result
    # =================================

    @staticmethod
    def declare_result(poll_id):

        poll = db.session.get(
            Poll,
            poll_id
        )


        if not poll:

            raise NotFoundError(
                "Poll not found"
            )


        if poll.status != "CLOSED":

            raise ValidationError(
                "Poll must be closed"
            )


        if poll.result_declared:

            raise ValidationError(
                "Result already declared"
            )


        poll.result_declared = True


        db.session.commit()


        logger.info(
            f"Result declared "
            f"for poll {poll_id}"
        )


        return {

            "message": (
                "Result declared"
            )
        }


    # =================================
    # Get Poll Result
    # =================================

    @staticmethod
    def get_poll_result(poll_id):

        poll = db.session.get(
            Poll,
            poll_id
        )


        if not poll:

            raise NotFoundError(
                "Poll not found"
            )


        candidates = Candidate.query.filter_by(
            poll_id=poll_id
        ).all()


        total_eligible = PollVoter.query.filter_by(
            poll_id=poll_id
        ).count()


        total_votes = Vote.query.filter_by(
            poll_id=poll_id
        ).count()


        candidate_results = []


        for candidate in candidates:

            vote_count = Vote.query.filter_by(

                poll_id=poll_id,

                candidate_id=(
                    candidate.candidate_id
                )

            ).count()


            vote_percentage = 0


            if total_votes:

                vote_percentage = round(
                    (vote_count / total_votes) * 100,
                    2
                )


            candidate_results.append({

                "candidate_id": candidate.candidate_id,

                "candidate_name": (
                    candidate.candidate_name
                ),

                "party_name": (
                    candidate.party.party_name
                    if candidate.party
                    else None
                ),

                "manifesto": candidate.manifesto,

                "votes": vote_count,

                "vote_percentage": vote_percentage
            })


        candidate_results.sort(
            key=lambda item: item["votes"],
            reverse=True
        )


        for index, item in enumerate(
            candidate_results,
            start=1
        ):

            item["rank"] = index


        winner = (
            candidate_results[0]
            if candidate_results and total_votes > 0
            else None
        )


        is_tie = False


        if winner and len(candidate_results) > 1:

            is_tie = (
                candidate_results[1]["votes"]
                == winner["votes"]
            )


        turnout_percentage = 0


        if total_eligible:

            turnout_percentage = round(
                (total_votes / total_eligible) * 100,
                2
            )


        return {

            "poll": poll.to_dict(),

            "summary": {

                "total_candidates": len(
                    candidate_results
                ),

                "total_eligible_voters": (
                    total_eligible
                ),

                "total_votes": total_votes,

                "turnout_percentage": (
                    turnout_percentage
                ),

                "is_tie": is_tie
            },

            "winner": winner,

            "candidates": candidate_results
        }

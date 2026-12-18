from flask import (
    current_app,
    url_for
)

try:

    from flask_mail import (
        Message
    )

except ImportError:

    Message = None

from app.extensions import (
    mail
)

from app.utils.logger import (
    logger
)


# =====================================
# Mail Service
# =====================================

class MailService:


    # =================================
    # Send Voter Password Mail
    # =================================

    @staticmethod
    def send_voter_password_mail(

        voter,

        password,

        poll
    ):

        if (
            not current_app.config.get(
                "MAIL_ENABLED"
            )
            or not mail
            or not Message
        ):

            return False


        login_url = url_for(
            "pages.voter_login_page",
            _external=True
        )

        dashboard_url = url_for(
            "pages.voter_dashboard",
            _external=True
        )


        subject = (
            "Your PollManager Voter Account - "
            "Password Change Required"
        )

        body = (
            f"Hello {voter.name},\n\n"
            f"Your voter account has been created for "
            f"the poll: {poll.title}.\n\n"
            f"Login email: {voter.email}\n"
            f"Temporary password: {password}\n\n"
            "IMPORTANT: Please log in with this temporary password "
            "and change it immediately on your first login. "
            "You must change your password before accessing "
            "the voter dashboard.\n\n"
            "Password must be at least 8 characters with uppercase, "
            "lowercase, and numbers.\n\n"
            f"Login: {login_url}\n"
            f"Dashboard: {dashboard_url}\n\n"
            "If you did not expect this email, please contact "
            "the poll administrator.\n\n"
            "PollManager Team"
        )


        try:

            message = Message(
                subject=subject,
                recipients=[
                    voter.email
                ],
                body=body
            )

            mail.send(message)

            return True

        except Exception as error:

            logger.warning(
                "Failed to send voter password mail "
                "to %s: %s",
                voter.email,
                error
            )

            return False


    # =================================
    # Send Forced Password Change Mail
    # =================================

    @staticmethod
    def send_forced_password_change_email(

        voter
    ):
        """
        Send email reminding voter to change password on first login.
        """

        if (
            not current_app.config.get(
                "MAIL_ENABLED"
            )
            or not mail
            or not Message
        ):

            return False


        dashboard_url = url_for(
            "pages.voter_dashboard",
            _external=True
        )


        subject = (
            "Complete Your Profile Setup - "
            "Change Your Password"
        )

        body = (
            f"Hello {voter.name},\n\n"
            "You have successfully logged in to your voter account. "
            "To proceed, you must change your temporary password.\n\n"
            f"Dashboard: {dashboard_url}\n\n"
            "Follow the password change prompt on your dashboard. "
            "Your new password must be at least 8 characters "
            "with uppercase, lowercase, and numbers.\n\n"
            "PollManager Team"
        )


        try:

            message = Message(
                subject=subject,
                recipients=[
                    voter.email
                ],
                body=body
            )

            mail.send(message)

            return True

        except Exception as error:

            logger.warning(
                "Failed to send password change reminder "
                "to %s: %s",
                voter.email,
                error
            )

            return False

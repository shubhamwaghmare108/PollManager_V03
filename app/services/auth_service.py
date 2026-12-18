from flask_jwt_extended import (
    create_access_token
)

from app.models.admin import (
    Admin
)

from app.models.voter import (
    Voter
)

from app.errors.exceptions import (
    AuthenticationError
)

from app.validators.validators import (
    validate_required
)


# =====================================
# Authentication Service
# =====================================

class AuthService:


    # =================================
    # Admin Login
    # =================================

    @staticmethod
    def admin_login(data):

        username = data.get("username")

        password = data.get("password")


        # =============================
        # Validation
        # =============================

        validate_required(
            username,
            "Username"
        )

        validate_required(
            password,
            "Password"
        )


        # =============================
        # Check Admin
        # =============================

        admin = Admin.query.filter_by(
            username=username
        ).first()


        if not admin:

            raise AuthenticationError(
                "Invalid username or password"
            )


        if not admin.check_password(
            password
        ):

            raise AuthenticationError(
                "Invalid username or password"
            )


        # =============================
        # Generate JWT Token
        # =============================

        token = create_access_token(

            identity=str(admin.admin_id),

            additional_claims={

                "role": "ADMIN",

                "username": (
                    admin.username
                )
            }
        )


        return {

            "token": token,

            "admin": admin.to_dict()
        }


    # =================================
    # Voter Login
    # =================================

    @staticmethod
    def voter_login(data):

        email = data.get("email")

        password = data.get("password")


        # =============================
        # Validation
        # =============================

        validate_required(
            email,
            "Email"
        )

        validate_required(
            password,
            "Password"
        )


        # =============================
        # Check Voter
        # =============================

        voter = Voter.query.filter_by(
            email=email
        ).first()


        if not voter:

            raise AuthenticationError(
                "Invalid email or password"
            )


        if not voter.check_password(
            password
        ):

            raise AuthenticationError(
                "Invalid email or password"
            )


        # =============================
        # Generate JWT Token
        # =============================

        token = create_access_token(

            identity=str(voter.voter_id),

            additional_claims={

                "role": "VOTER",

                "email": voter.email
            }
        )


        voter_data = voter.to_dict()
        voter_data["password_change_required"] = (
            voter.password_change_required
        )


        return {

            "token": token,

            "voter": voter_data
        }
import re

from app.errors.exceptions import (
    ValidationError
)


# =====================================
# Validate Required Field
# =====================================

def validate_required(

    value,

    field_name
):

    if not value:

        raise ValidationError(
            f"{field_name} is required"
        )


# =====================================
# Validate Email
# =====================================

def validate_email(email):

    pattern = r"^[^@]+@[^@]+\.[^@]+$"


    if not re.match(pattern, email):

        raise ValidationError(
            "Invalid email address"
        )


# =====================================
# Validate Password Length
# =====================================

def validate_password(password):

    if len(password) < 6:

        raise ValidationError(
            (
                "Password must contain "
                "at least 6 characters"
            )
        )


# =====================================
# Validate CSV File
# =====================================

def validate_csv_file(filename):

    if not filename.endswith(".csv"):

        raise ValidationError(
            "Only CSV files are allowed"
        )


# =====================================
# Validate Poll Status
# =====================================

def validate_poll_status(

    poll,

    allowed_status
):

    if poll.status != allowed_status:

        raise ValidationError(

            f"Poll must be "

            f"{allowed_status}"
        )
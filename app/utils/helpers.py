import os
import string
import secrets
import random

from werkzeug.utils import (
    secure_filename
)

from app.config import Config


# =====================================
# Generate Random Password
# =====================================

def generate_random_password(length=12):
    """
    Generate a secure random password with mixed case, numbers, and special characters.
    
    Args:
        length (int): Length of password (minimum 12)
    
    Returns:
        str: Random secure password
    """
    if length < 12:
        length = 12
    
    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = "!@#$%^&*_+-=[]{}|;:,.<>?"
    
    # Ensure at least one character from each set
    password_chars = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(special_chars)
    ]
    
    # Fill remaining length with random characters from all sets
    all_chars = lowercase + uppercase + digits + special_chars
    password_chars.extend(
        secrets.choice(all_chars) 
        for _ in range(length - len(password_chars))
    )
    
    # Shuffle to avoid predictable patterns
    random.shuffle(password_chars)
    
    return "".join(password_chars)


# =====================================
# Check Allowed File
# =====================================

def allowed_file(filename):

    return (

        "." in filename

        and

        filename.rsplit(

            ".",

            1

        )[1].lower()

        in Config.ALLOWED_EXTENSIONS
    )


# =====================================
# Save Uploaded File
# =====================================

def save_uploaded_file(file):

    filename = secure_filename(
        file.filename
    )


    upload_path = os.path.join(

        Config.UPLOAD_FOLDER,

        filename
    )


    file.save(upload_path)


    return upload_path
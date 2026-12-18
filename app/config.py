import os

from dotenv import load_dotenv


# =====================================
# Load Environment Variables
# =====================================

load_dotenv()


def env_bool(name, default=False):

    value = os.getenv(name)


    if value is None:

        return default


    return value.lower() in {

        "1",

        "true",

        "yes",

        "on"
    }


# =====================================
# Config Class
# =====================================

class Config:


    # =================================
    # Flask Config
    # =================================

    SECRET_KEY = os.getenv(
        "SECRET_KEY"
    )


    # =================================
    # JWT Config
    # =================================

    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY"
    )


    # =================================
    # Database Config
    # =================================

    DB_USER = os.getenv(
        "DB_USER"
    )

    DB_PASSWORD = os.getenv(
        "DB_PASSWORD"
    )

    DB_HOST = os.getenv(
        "DB_HOST"
    )

    DB_PORT = os.getenv(
        "DB_PORT"
    )

    DB_NAME = os.getenv(
        "DB_NAME"
    )


    SQLALCHEMY_DATABASE_URI = (

        f"mysql+pymysql://"

        f"{DB_USER}:"

        f"{DB_PASSWORD}@"

        f"{DB_HOST}:"

        f"{DB_PORT}/"

        f"{DB_NAME}"
    )


    SQLALCHEMY_TRACK_MODIFICATIONS = (
        False
    )


    # =================================
    # Upload Config
    # =================================

    UPLOAD_FOLDER = "uploads"


    ALLOWED_EXTENSIONS = {
        "csv"
    }


    # =================================
    # Mail Config
    # =================================

    MAIL_ENABLED = env_bool(
        "MAIL_ENABLED",
        False
    )

    MAIL_SERVER = os.getenv(
        "MAIL_SERVER",
        "localhost"
    )

    MAIL_PORT = int(
        os.getenv(
            "MAIL_PORT",
            "25"
        )
    )

    MAIL_USE_TLS = env_bool(
        "MAIL_USE_TLS",
        False
    )

    MAIL_USE_SSL = env_bool(
        "MAIL_USE_SSL",
        False
    )

    MAIL_USERNAME = os.getenv(
        "MAIL_USERNAME"
    ) or None

    MAIL_PASSWORD = os.getenv(
        "MAIL_PASSWORD"
    ) or None

    MAIL_DEFAULT_SENDER = (
        os.getenv(
            "MAIL_DEFAULT_SENDER"
        )
        or MAIL_USERNAME
    )

    MAIL_SUPPRESS_SEND = not MAIL_ENABLED

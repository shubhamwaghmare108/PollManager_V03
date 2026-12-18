from flask import (
    Blueprint,
    request,
    jsonify
)

from app.services.auth_service import (
    AuthService
)

from app.errors.exceptions import (
    ValidationError
)

from app.utils.logger import (
    logger
)


# =====================================
# Auth Blueprint
# =====================================

auth_bp = Blueprint(

    "auth",

    __name__,

    url_prefix="/auth"
)


# =====================================
# Admin Login
# =====================================

@auth_bp.route(

    "/admin/login",

    methods=["POST"]
)

def admin_login():

    data = request.get_json()


    if not data:

        raise ValidationError(
            "Request body is required"
        )


    result = AuthService.admin_login(
        data
    )


    logger.info(
        "Admin logged in"
    )


    return jsonify({

        "success": True,

        "data": result
    })


# =====================================
# Voter Login
# =====================================

@auth_bp.route(

    "/voter/login",

    methods=["POST"]
)

def voter_login():

    data = request.get_json()


    if not data:

        raise ValidationError(
            "Request body is required"
        )


    result = AuthService.voter_login(
        data
    )


    logger.info(
        "Voter logged in"
    )


    return jsonify({

        "success": True,

        "data": result
    })
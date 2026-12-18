from flask import (
    jsonify
)

from app.errors.exceptions import (
    AppError
)

from app.extensions import db

from app.extensions import jwt

from app.utils.logger import (
    logger
)


# =====================================
# Register Error Handlers
# =====================================

def register_error_handlers(app):


    # =================================
    # Custom Application Errors
    # =================================

    @app.errorhandler(AppError)
    def handle_app_error(error):

        logger.error(
            error.message
        )


        db.session.rollback()


        return jsonify({

            "success": False,

            "message": error.message
        }), error.status_code


    # =================================
    # JWT Errors
    # =================================

    @jwt.unauthorized_loader
    def handle_missing_token(error):

        return jsonify({

            "success": False,

            "message": "Authorization token is required"
        }), 401


    @jwt.invalid_token_loader
    def handle_invalid_token(error):

        return jsonify({

            "success": False,

            "message": "Invalid authorization token"
        }), 422


    @jwt.expired_token_loader
    def handle_expired_token(
        jwt_header,
        jwt_payload
    ):

        return jsonify({

            "success": False,

            "message": "Authorization token has expired"
        }), 401


    @jwt.revoked_token_loader
    def handle_revoked_token(
        jwt_header,
        jwt_payload
    ):

        return jsonify({

            "success": False,

            "message": "Authorization token has been revoked"
        }), 401


    @jwt.needs_fresh_token_loader
    def handle_stale_token(
        jwt_header,
        jwt_payload
    ):

        return jsonify({

            "success": False,

            "message": "Fresh authorization token is required"
        }), 401


    # =================================
    # 404 Error
    # =================================

    @app.errorhandler(404)
    def handle_not_found(error):

        return jsonify({

            "success": False,

            "message": "Resource not found"
        }), 404


    # =================================
    # 500 Error
    # =================================

    @app.errorhandler(500)
    def handle_server_error(error):

        logger.exception(
            "Internal server error"
        )


        db.session.rollback()


        return jsonify({

            "success": False,

            "message": (
                "Internal server error"
            )
        }), 500

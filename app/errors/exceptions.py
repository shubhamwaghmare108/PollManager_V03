# =====================================
# Base Application Exception
# =====================================

class AppError(Exception):

    status_code = 400


    def __init__(

        self,

        message="Application Error"
    ):

        self.message = message

        super().__init__(
            self.message
        )


# =====================================
# Validation Error
# =====================================

class ValidationError(AppError):

    status_code = 400


# =====================================
# Authentication Error
# =====================================

class AuthenticationError(AppError):

    status_code = 401


# =====================================
# Authorization Error
# =====================================

class AuthorizationError(AppError):

    status_code = 403


# =====================================
# Not Found Error
# =====================================

class NotFoundError(AppError):

    status_code = 404
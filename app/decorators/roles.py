from functools import wraps

from flask_jwt_extended import (
    verify_jwt_in_request,
    get_jwt
)

from app.errors.exceptions import (
    AuthorizationError
)


# =====================================
# Admin Required Decorator
# =====================================

def admin_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        verify_jwt_in_request()


        claims = get_jwt()


        if claims.get("role") != "ADMIN":

            raise AuthorizationError(

                "Admin access required"
            )


        return function(
            *args,
            **kwargs
        )

    return wrapper


# =====================================
# Voter Required Decorator
# =====================================

def voter_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        verify_jwt_in_request()


        claims = get_jwt()


        if claims.get("role") != "VOTER":

            raise AuthorizationError(

                "Voter access required"
            )


        return function(
            *args,
            **kwargs
        )

    return wrapper
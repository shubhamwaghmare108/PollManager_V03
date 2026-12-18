from app.routes.auth_routes import (
    auth_bp
)

from app.routes.admin_routes import (
    admin_bp
)

from app.routes.voter_routes import (
    voter_bp
)

from app.routes.page_routes import (
    page_bp
)


__all__ = [

    "auth_bp",

    "admin_bp",

    "voter_bp",

    "page_bp"
]
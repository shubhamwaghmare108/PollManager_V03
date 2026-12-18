from flask import (
    Blueprint,
    redirect,
    render_template,
    url_for
)


# =====================================
# Page Blueprint
# =====================================

page_bp = Blueprint(

    "pages",

    __name__
)


# =====================================
# Home Page
# =====================================

@page_bp.route("/")

def home():

    return render_template(
        "home.html"
    )


# =====================================
# Admin Login Page
# =====================================

@page_bp.route("/admin/login")

def admin_login_page():

    return render_template(
        "auth/admin_login.html"
    )


# =====================================
# Voter Login Page
# =====================================

@page_bp.route("/voter/login")

def voter_login_page():

    return render_template(
        "auth/voter_login.html"
    )


# =====================================
# Admin Dashboard
# =====================================

@page_bp.route("/admin/dashboard")

def admin_dashboard():

    return render_template(
        "admin/dashboard.html"
    )


# =====================================
# Create Poll Page
# =====================================

@page_bp.route("/admin/create-poll")

def create_poll_page():

    return render_template(
        "admin/create_poll.html"
    )


# =====================================
# Polls Page
# =====================================

@page_bp.route("/admin/polls-page")

def polls_page():

    return render_template(
        "admin/polls.html"
    )


# =====================================
# Poll Details Page
# =====================================

@page_bp.route("/admin/polls-page/<int:poll_id>")

def poll_details_page(poll_id: int):

    return render_template(
        "admin/poll_details.html",
        poll_id=poll_id
    )


# =====================================
# Add Party Page
# =====================================

@page_bp.route(
    "/admin/polls/<int:poll_id>/parties"
)

def add_party_page(poll_id: int):

    return render_template(
        "admin/add_party.html",
        poll_id=poll_id
    )


# =====================================
# Add Candidate Page
# =====================================

@page_bp.route(
    "/admin/polls/<int:poll_id>/candidates"
)

def add_candidate_page(poll_id):

    return render_template(
        "admin/add_candidate.html",
        poll_id=poll_id
    )


# =====================================
# Upload Voters Page
# =====================================

@page_bp.route(
    "/admin/polls/<int:poll_id>/upload-voters"
)

def upload_voters_page(poll_id):

    return render_template(
        "admin/upload_voters.html",
        poll_id=poll_id
    )


# =====================================
# Admin Result Page
# =====================================

@page_bp.route(
    "/admin/polls/<int:poll_id>/results"
)

def admin_results_page(poll_id):

    return render_template(
        "admin/results.html",
        poll_id=poll_id
    )


# =====================================
# Admin View Result Page
# =====================================

@page_bp.route(
    "/admin/polls/<int:poll_id>/view-result"
)

def admin_view_result_page(poll_id):

    return redirect(
        url_for(
            "pages.admin_results_page",
            poll_id=poll_id
        )
    )


# =====================================
# Poll Voters Page
# =====================================

@page_bp.route(
    "/admin/polls/<int:poll_id>/voters"
)

def voters_page(poll_id):

    return render_template(
        "admin/voters.html",
        poll_id=poll_id
    )


# =====================================
# Voter Dashboard
# =====================================

@page_bp.route("/voter/dashboard")

def voter_dashboard():

    return render_template(
        "voter/dashboard.html"
    )


# =====================================
# Poll Candidates Page
# =====================================

@page_bp.route(
    "/voter/polls/<int:poll_id>"
)

def poll_candidates_page(poll_id):

    return render_template(
        "voter/poll_candidates.html",
        poll_id=poll_id
    )


# =====================================
# Voter Result Page
# =====================================

@page_bp.route(
    "/voter/polls/<int:poll_id>/result"
)

def voter_result_page(poll_id):

    return render_template(
        "voter/result.html",
        poll_id=poll_id
    )

# =====================================
# Candidates List Page
# =====================================

@page_bp.route(
    "/admin/polls/<int:poll_id>/candidates-list"
)

def candidates_page(poll_id):

    return render_template(
        "admin/candidates.html",
            poll_id=poll_id
    )


# =====================================
# Vote Page
# =====================================

@page_bp.route(
    "/voter/polls/<int:poll_id>/vote"
)

def vote_page(poll_id):

    return render_template(
        "voter/vote.html",
        poll_id=poll_id
    )

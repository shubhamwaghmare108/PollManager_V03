// =====================================
// Shared Browser Helpers
// =====================================

const PollManager = {

    getToken(role) {

        return localStorage.getItem(
            `${role}_token`
        );
    },

    authHeaders(role) {

        const token = this.getToken(role);

        return token
            ? {
                "Authorization": `Bearer ${token}`
            }
            : {};
    },

    jsonHeaders(role) {

        return {
            ...this.authHeaders(role),
            "Content-Type": "application/json"
        };
    },

    pollIdFromPath() {

        const parts = window.location.pathname.split("/");
        const index = parts.indexOf("polls");

        return parts[index + 1];
    },

    lastPathSegment() {

        const parts = window.location.pathname.split("/");

        return parts[parts.length - 1];
    },

    escapeHtml(value) {

        return String(value || "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    },

    redirectIfMissingToken(role, target) {

        if (!this.getToken(role)) {

            window.location.href = target;

            return true;
        }


        return false;
    }
};


// =====================================
// Confirm Actions
// =====================================

function confirmAction(message) {

    return confirm(message);
}


// =====================================
// Confirm Poll Start
// =====================================

function confirmStartPoll() {

    return confirmAction(
        "Are you sure you want to start this poll?"
    );
}


// =====================================
// Confirm Poll Stop
// =====================================

function confirmStopPoll() {

    return confirmAction(
        "Are you sure you want to stop this poll?"
    );
}


// =====================================
// Confirm Result Declaration
// =====================================

function confirmDeclareResult() {

    return confirmAction(
        "Declare poll result?"
    );
}


// =====================================
// Confirm Vote Casting
// =====================================

function confirmVote() {

    return confirmAction(
        "Are you sure you want to cast your vote?"
    );
}


// =====================================
// Auto Close Alerts
// =====================================

setTimeout(() => {

    const alerts = document.querySelectorAll(
        ".alert"
    );

    alerts.forEach(alert => {

        const bsAlert = new bootstrap.Alert(
            alert
        );

        bsAlert.close();
    });

}, 3000);

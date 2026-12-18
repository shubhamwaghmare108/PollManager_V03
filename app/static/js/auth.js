function getAuthHeaders() {

    let token = null;

    const currentPath = window.location.pathname;

    if (currentPath.includes('/admin/')) {

        token = localStorage.getItem(
            'admin_token'
        );

    } else if (
        currentPath.includes('/voter/')
    ) {

        token = localStorage.getItem(
            'voter_token'
        );

    } else {

        token =
            localStorage.getItem(
                'admin_token'
            ) ||

            localStorage.getItem(
                'voter_token'
            );
    }

    const headers = {

        "Content-Type":
            "application/json"
    };

    // Only add Authorization
    // if token exists

    if (token) {

        headers["Authorization"] =
            `Bearer ${token}`;
    }

    return headers;
}
// Handles both login pages. The template only needs to expose a form id.

const loginConfigs = {

    adminLoginForm: {
        endpoint: "/auth/admin/login",
        tokenKey: "admin_token",
        roleKey: "admin_role",
        role: "ADMIN",
        redirectTo: "/admin/dashboard",
        fields: [
            "username",
            "password"
        ]
    },

    voterLoginForm: {
        endpoint: "/auth/voter/login",
        tokenKey: "voter_token",
        roleKey: "voter_role",
        role: "VOTER",
        redirectTo: "/voter/dashboard",
        fields: [
            "email",
            "password"
        ]
    }
};


async function handleLogin(event, config) {

    event.preventDefault();


    const payload = {};


    config.fields.forEach(field => {

        payload[field] = document.getElementById(
            field
        ).value;
    });


    const response = await fetch(
        config.endpoint,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        }
    );

    const result = await response.json();


    if (!result.success) {

        alert(result.message);

        return;
    }


    localStorage.setItem(
        config.tokenKey,
        result.data.token
    );

    localStorage.setItem(
        config.roleKey,
        config.role
    );

    window.location.href = config.redirectTo;
}


Object.entries(loginConfigs).forEach(([formId, config]) => {

    const form = document.getElementById(formId);


    if (form) {

        form.addEventListener(
            "submit",
            event => handleLogin(
                event,
                config
            )
        );
    }
});

if (!PollManager.redirectIfMissingToken("admin", "/admin/login")) {

    const pollId = PollManager.pollIdFromPath();

    const form = document.getElementById("uploadForm");

    const fileInput = document.getElementById("csvFile");

    const resultContainer = document.getElementById("uploadResult");

    const uploadBtn = form.querySelector("button");


    // =========================================
    // Render Upload Result
    // =========================================

    function renderUploadResult(data) {

        const alertType =
            data.skipped > 0 || data.email_failed > 0
                ? "alert-warning"
                : "alert-success";


        resultContainer.innerHTML = `

            <div class="alert ${alertType}">

                <h5>
                    Upload Completed
                </h5>

                <hr>

                <p>
                    Inserted:
                    <strong>${data.inserted}</strong>
                </p>

                <p>
                    Skipped:
                    <strong>${data.skipped}</strong>
                </p>

                <p>
                    Emails Sent:
                    <strong>${data.email_sent || 0}</strong>
                </p>

                <p>
                    Emails Failed or Disabled:
                    <strong>${data.email_failed || 0}</strong>
                </p>

                <small class="text-muted">

                Email notifications depend on mail server configuration.

                </small>

            </div>
        `;
    }


    // =========================================
    // Render Error
    // =========================================

    function renderError(message) {

        resultContainer.innerHTML = `

            <div class="alert alert-danger">

                ${message}

            </div>
        `;
    }


    // =========================================
    // Handle Form Submit
    // =========================================

    form.addEventListener("submit", async event => {

        event.preventDefault();


        // =========================================
        // Validate File
        // =========================================

        const file = fileInput.files[0];


        if (!file) {

            alert("Please select CSV file");

            return;
        }


        // =========================================
        // Validate Extension
        // =========================================

        if (!file.name.toLowerCase().endsWith(".csv")) {

            alert("Only CSV files are allowed");

            return;
        }


        // =========================================
        // Disable Button
        // =========================================

        uploadBtn.disabled = true;

        uploadBtn.innerText = "Uploading...";


        // =========================================
        // Loading State
        // =========================================

        resultContainer.innerHTML = `

            <div class="alert alert-info">

                Processing upload...
                Please wait.

            </div>
        `;


        try {

            // =========================================
            // Build Form Data
            // =========================================

            const formData = new FormData();

            formData.append("file", file);


            // =========================================
            // API Request
            // =========================================

            const response = await fetch(
                `/admin/api/polls/${pollId}/upload-voters`,
                {
                    method: "POST",

                    headers: {
                        Authorization:
                            `Bearer ${localStorage.getItem("admin_token")}`
                    },

                    body: formData
                }
            );


            // =========================================
            // Parse Response
            // =========================================

            const result = await response.json();


            // =========================================
            // Success
            // =========================================

            if (response.ok && result.success) {

                renderUploadResult(result.data);

                form.reset();

            } else {

                renderError(
                    result.message || "Upload failed"
                );
            }

        } catch (error) {

            console.error(error);

            renderError(
                "Server error occurred during upload"
            );

        } finally {

            // =========================================
            // Re-enable Button
            // =========================================

            uploadBtn.disabled = false;

            uploadBtn.innerText = "Upload Voters";
        }
    });
}
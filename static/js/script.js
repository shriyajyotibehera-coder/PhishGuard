
// =====================================
// CONNECT HTML ELEMENTS
// =====================================

const urlForm = document.getElementById("url-form");

const urlInput = document.getElementById("url-input");

const scanMessage = document.getElementById("scan-message");

const resultCard = document.getElementById("result-card");

const resultUrl = document.getElementById("result-url");

const resultStatus = document.getElementById("result-status");

const resultScore = document.getElementById("result-score");

const resultReasons = document.getElementById("result-reasons");

const resultNote = document.getElementById("result-note");

const scanButton = document.getElementById("scan-button");


// =====================================
// CHECK REQUIRED HTML ELEMENTS
// =====================================

if (
    !urlForm ||
    !urlInput ||
    !scanMessage ||
    !resultCard ||
    !resultUrl ||
    !resultStatus ||
    !resultScore ||
    !resultReasons ||
    !resultNote ||
    !scanButton
) {

    console.error(
        "PhishGuard: Required HTML elements are missing."
    );

}


// =====================================
// HANDLE FORM SUBMISSION
// =====================================

else {

    urlForm.addEventListener("submit", async function(event) {

        // Prevent page refresh
        event.preventDefault();


        // Hide old result
        resultCard.hidden = true;

        resultCard.classList.remove(
            "low",
            "medium",
            "high"
        );


        // Clear previous reasons
        resultReasons.replaceChildren();


        // Get entered URL
        const enteredUrl = urlInput.value.trim();


        // =====================================
        // CHECK EMPTY INPUT
        // =====================================

        if (enteredUrl === "") {

            scanMessage.textContent =
                "Please enter a website URL.";

            return;

        }


        // =====================================
        // CHECK URL FORMAT
        // =====================================

        try {

            const parsedUrl = new URL(enteredUrl);


            // Allow only HTTP and HTTPS

            if (
                parsedUrl.protocol !== "http:" &&
                parsedUrl.protocol !== "https:"
            ) {

                scanMessage.textContent =
                    "Please enter an HTTP or HTTPS URL.";

                return;

            }

        }

        catch (error) {

            scanMessage.textContent =
                "Invalid URL. Example: https://example.com";

            return;

        }


        // =====================================
        // SEND URL TO PYTHON BACKEND
        // =====================================

        scanMessage.textContent =
            "Analysing URL...";

        scanButton.disabled = true;

        scanButton.textContent = "Scanning...";


        try {

            const response = await fetch("/api/scan", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    url: enteredUrl
                })

            });


            // Receive JSON response

            const data = await response.json();


            // Check backend response

            if (!response.ok) {

                throw new Error(
                    data.error || "Unable to analyse this URL."
                );

            }


            // =====================================
            // DISPLAY PYTHON RESULTS
            // =====================================

            const riskLevel =
                String(data.risk_level || "").toLowerCase();


            if (!["low", "medium", "high"].includes(riskLevel)) {

                throw new Error("Invalid result returned by the server.");

            }


            resultUrl.textContent = data.url;

            resultStatus.textContent =
                riskLevel.toUpperCase() + " RISK ASSESSMENT";


            resultScore.textContent =
                "Risk Score: " + data.risk_score + "/100";


            // =====================================
            // DISPLAY DETECTION REASONS
            // =====================================

            resultReasons.replaceChildren();


            if (Array.isArray(data.reasons)) {

                data.reasons.forEach(function(reason) {

                    const listItem = document.createElement("li");

                    listItem.textContent = reason;

                    resultReasons.appendChild(listItem);

                });

            }


            // Display explanation

            resultNote.textContent = data.message || "";


            // Apply risk colour

            resultCard.classList.add(riskLevel);


            // Show result

            resultCard.hidden = false;


            scanMessage.textContent =
                "URL analysis completed successfully.";

        }


        // =====================================
        // HANDLE ERRORS
        // =====================================

        catch (error) {

            scanMessage.textContent =
                error.message || "Something went wrong.";

        }


        // =====================================
        // RESTORE SCAN BUTTON
        // =====================================

        finally {

            scanButton.disabled = false;

            scanButton.textContent = "Analyse URL →";

        }

    });

}

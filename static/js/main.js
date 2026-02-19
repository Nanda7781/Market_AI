// -----------------------------
// CAMPAIGN GENERATOR
// -----------------------------

async function generateCampaign() {
    const resultBox = document.getElementById("campaign_result");
    resultBox.innerText = "Generating campaign... ⏳";

    const product = document.getElementById("product").value;
    const audience = document.getElementById("audience").value;
    const platform = document.getElementById("platform").value;

    try {
        const response = await fetch("/generate_campaign", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                product: product,
                audience: audience,
                platform: platform
            })
        });

        const data = await response.json();

        if (data.campaign) {
            resultBox.innerText = data.campaign;
        } else if (data.error) {
            resultBox.innerText = "Error: " + data.error;
        } else {
            resultBox.innerText = "Unexpected response.";
        }

    } catch (error) {
        resultBox.innerText = "Server error.";
    }
}


// -----------------------------
// SALES PITCH GENERATOR
// -----------------------------

async function generatePitch() {
    const resultBox = document.getElementById("pitch_result");
    resultBox.innerText = "Generating pitch... ⏳";

    const product = document.getElementById("pitch_product").value;
    const audience = document.getElementById("pitch_audience").value;

    try {
        const response = await fetch("/generate_pitch", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                product: product,
                audience: audience
            })
        });

        const data = await response.json();

        if (data.sales_pitch) {
            resultBox.innerText = data.sales_pitch;
        } else if (data.error) {
            resultBox.innerText = "Error: " + data.error;
        } else {
            resultBox.innerText = "Unexpected response.";
        }

    } catch (error) {
        resultBox.innerText = "Server error.";
    }
}


// -----------------------------
// LEAD SCORING
// -----------------------------

async function calculateLead() {
    const resultBox = document.getElementById("lead_result");
    resultBox.innerText = "Calculating lead score... ⏳";

    const budget = document.getElementById("budget").value;
    const company_size = document.getElementById("company_size").value;
    const engagement = document.getElementById("engagement").value;

    try {
        const response = await fetch("/lead_score", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                budget: budget,
                company_size: company_size,
                engagement: engagement
            })
        });

        const data = await response.json();

        if (data.score !== undefined) {
            resultBox.innerText =
                "Score: " + data.score +
                "\nQualification: " + data.qualification;
        } else if (data.error) {
            resultBox.innerText = "Error: " + data.error;
        } else {
            resultBox.innerText = "Unexpected response.";
        }

    } catch (error) {
        resultBox.innerText = "Server error.";
    }
}

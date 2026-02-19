from flask import Flask, request, jsonify, render_template
from campaign_generator import generate_campaign
from sales_generator import generate_sales_pitch
from lead_scoring import calculate_lead_score

app = Flask(__name__)

# -----------------------
# PAGE ROUTES
# -----------------------

@app.route("/")
def dashboard():
    return render_template("index.html")

@app.route("/campaign")
def campaign_page():
    return render_template("campaign.html")

@app.route("/pitch")
def pitch_page():
    return render_template("pitch.html")

@app.route("/lead")
def lead_page():
    return render_template("lead.html")


# -----------------------
# API ROUTES
# -----------------------

@app.route("/generate_campaign", methods=["POST"])
def campaign():
    try:
        data = request.get_json()

        product = data.get("product", "")
        audience = data.get("audience", "")
        platform = data.get("platform", "")

        result = generate_campaign(product, audience, platform)

        return jsonify({"campaign": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/generate_pitch", methods=["POST"])
def pitch():
    try:
        data = request.get_json()

        product = data.get("product", "")
        audience = data.get("audience", "")

        result = generate_sales_pitch(product, audience)

        return jsonify({"sales_pitch": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/lead_score", methods=["POST"])
def lead_score():
    try:
        data = request.get_json()

        result = calculate_lead_score(data)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)

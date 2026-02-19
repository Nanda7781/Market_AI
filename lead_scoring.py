def calculate_lead_score(data):
    try:
        budget = int(data.get("budget", 0))
        company_size = data.get("company_size", "").lower()
        engagement = data.get("engagement", "").lower()

        score = 0

        if budget > 50000:
            score += 40
        elif budget > 20000:
            score += 25
        else:
            score += 10

        if company_size == "enterprise":
            score += 30
        elif company_size == "medium":
            score += 20
        else:
            score += 10

        if engagement == "high":
            score += 30
        elif engagement == "medium":
            score += 20
        else:
            score += 10

        if score >= 80:
            qualification = "Hot 🔥"
        elif score >= 50:
            qualification = "Warm 🌤"
        else:
            qualification = "Cold ❄"

        return {
            "score": score,
            "qualification": qualification
        }

    except Exception as e:
        return {"error": str(e)}

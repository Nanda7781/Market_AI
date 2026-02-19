import os
import requests
import re
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("Groq_key")
URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.3-70b-versatile"


# -----------------------------
# MARKDOWN CLEANER FUNCTION
# -----------------------------
def clean_output(text):
    if not text:
        return ""

    # Remove bold/italic stars
    text = re.sub(r"\*\*", "", text)
    text = re.sub(r"\*", "", text)

    # Remove markdown headings ###
    text = re.sub(r"#+", "", text)

    # Remove backticks
    text = re.sub(r"`", "", text)

    # Remove long dashed lines
    text = re.sub(r"-{2,}", "", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# -----------------------------
# GROQ API CALL
# -----------------------------
def call_groq(prompt):

    if not API_KEY:
        return "Error: API key not configured."

    headers = {
        "Authorization": f"Bearer {API_KEY.strip()}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()

        data = response.json()
        raw_output = data["choices"][0]["message"]["content"]

        # CLEAN MARKDOWN BEFORE RETURNING
        cleaned_output = clean_output(raw_output)

        return cleaned_output

    except requests.exceptions.HTTPError as http_err:
        return f"HTTP error: {str(http_err)}"

    except requests.exceptions.ConnectionError:
        return "Connection error. Check internet."

    except requests.exceptions.Timeout:
        return "Request timed out."

    except requests.exceptions.RequestException as e:
        return f"General error: {str(e)}"

    except KeyError:
        return "Unexpected response format from AI."

import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("Groq_key").strip()

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "model": "llama-3.3-70b-versatile",
    "messages": [
        {"role": "user", "content": "Say hello in one sentence."}
    ],
    "temperature": 0.7
}

response = requests.post(url, headers=headers, json=payload)

response = requests.post(url, headers=headers, json=payload)

data = response.json()

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("\n✅ AI Response:\n")
    print(data["choices"][0]["message"]["content"])
else:
    print("Error:", data)

# app.py
# groq_service.py
# campaign_generator.py
# sales_generator.py
# lead_scoring.py

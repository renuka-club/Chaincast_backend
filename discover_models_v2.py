import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

with open("available_models.txt", "w", encoding="utf-8") as f:
    if not api_key:
        f.write("ERROR: No GOOGLE_API_KEY found\n")
    else:
        url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                models = response.json().get('models', [])
                for m in models:
                    if "generateContent" in m.get("supportedGenerationMethods", []):
                        f.write(f"{m['name'].replace('models/', '')}\n")
            else:
                f.write(f"ERROR: {response.status_code} - {response.text}\n")
        except Exception as e:
            f.write(f"FAILED: {e}\n")

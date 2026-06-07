import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("ERROR: No GOOGLE_API_KEY found")
else:
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    print(f"Fetching models from: {url.split('key=')[0]}key=HIDDEN")
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            models = response.json().get('models', [])
            print("AVAILABLE MODELS:")
            for m in models:
                if "generateContent" in m.get("supportedGenerationMethods", []):
                    print(f" - {m['name'].replace('models/', '')}")
        else:
            print(f"ERROR: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"FAILED: {e}")

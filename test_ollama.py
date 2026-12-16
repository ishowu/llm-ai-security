
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

payload = {
    "model": "llama3.2:3b",
    "messages": [
        {
            "role": "user",
            "content": "Explain direct prompt injection in AI security."
        }
    ],
    "stream": False
}

try:
    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    print("\n--- MODEL RESPONSE ---\n")
    print(result["message"]["content"])

except requests.exceptions.RequestException as error:
    print(f"Connection error: {error}")

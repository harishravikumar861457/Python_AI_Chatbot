
import os
import json
import urllib.request
import urllib.error
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("API Key Missing!")
    exit()

API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    "models/gemini-3.8-flash:generateContent"
    f"?key={API_KEY}"
)

print("\n================================")
print("       PYTHON AI CHATBOT")
print("================================")

name = input("\nEnter your name: ")

print(f"\nWelcome {name}!")
print("Type 'exit' to quit.\n")

while True:

    question = input(f"{name}: ")

    if question.lower().strip() == "exit":
        print("Thank you for using AI Chatbot!")
        break

    data = {
        "contents": [
            {
                "parts": [
                    {"text": question}
                ]
            }
        ]
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["candidates"][0]["content"]["parts"][0]["text"]

        print("\nAI:", answer, "\n")

    except Exception as e:
        print("\nError:", e, "\n")

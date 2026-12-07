
import os
from dotenv import load_dotenv
from google import genai

print("Starting Gemini AI Project...")

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: API key not found in .env file")
else:
    print("API key loaded successfully!")

    # Connect to Gemini
    client = genai.Client(api_key=api_key)

    print("Connecting to Gemini...")

    # Generate response
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Explain Artificial Intelligence in simple words."
    )

    print("\n===== LLM RESPONSE =====")
    print(response.text)
    print("========================")


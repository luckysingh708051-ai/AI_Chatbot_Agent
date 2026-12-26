import os
from dotenv import load_dotenv
from google import genai
from PIL import Image

load_dotenv()

def analyze_image(image_path, question):
    try:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            return "❌ GEMINI_API_KEY is not set. Add it in your Render service → Environment tab (or local .env file)."

        client = genai.Client(api_key=api_key)
        image = Image.open(image_path)

        response = client.models.generate_content(
            model="gemini-3.5-flash",   # <-- Use this model
            contents=[
                question,
                image
            ]
        )

        return response.text

    except Exception as e:
        return f"❌ Image Error: {e}"
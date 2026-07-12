import os
from dotenv import load_dotenv
from google import genai
from PIL import Image

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

image = Image.open("uploads/photo.jpg")   # Change this if your image has a different name

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=[
            "Describe this image in detail.",
            image
        ]
    )

    print(response.text)

except Exception as e:
    print(e)
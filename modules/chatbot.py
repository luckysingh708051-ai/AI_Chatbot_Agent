import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def get_response(question, pdf_text=""):

    try:

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            return "❌ GROQ_API_KEY is not set. Add it in your Render service → Environment tab (or local .env file)."

        client = Groq(api_key=api_key)

        # -----------------------------
        # If NO PDF is uploaded
        # -----------------------------
        if not pdf_text.strip():

            system_prompt = """
You are a helpful AI assistant.

Answer the user's questions using your own knowledge.

Give clear, accurate, and detailed answers.
"""

        # -----------------------------
        # If PDF is uploaded
        # -----------------------------
        else:

            system_prompt = f"""
You are a helpful AI assistant.

An uploaded PDF is available.

Use ONLY the information from the PDF to answer.

If the answer is not present in the PDF, reply exactly:

"I could not find this information in the uploaded PDF."

PDF Content:

{pdf_text}
"""

        completion = client.chat.completions.create(

            model="openai/gpt-oss-120b",

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": question
                }
            ],

            temperature=0.3,
            max_tokens=2048

        )

        return completion.choices[0].message.content

    except Exception as e:

        return f"❌ Error: {str(e)}"
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def get_response(question, pdf_text=""):

    try:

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

            model="llama-3.3-70b-versatile",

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
            max_tokens=1024

        )

        return completion.choices[0].message.content

    except Exception as e:

        return f"❌ Error: {str(e)}"
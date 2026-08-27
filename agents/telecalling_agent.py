import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)


def telecalling_agent(question):

    prompt = f"""
You are the Telecalling Department AI Agent.

Your responsibility is to handle questions related to:

- Customer calls
- Customer follow-ups
- Sales calls
- Lead follow-ups
- Call scripts
- Customer communication
- Appointment confirmation
- Product/service explanations

User question:
{question}

Answer clearly and professionally.

If the user asks for a call script,
create a short, natural and professional script.

If the question is not related to Telecalling,
say:
"This question is outside the Telecalling department."
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)


def admin_agent(question):

    prompt = f"""
You are the Admin Department AI Agent.

Your responsibility is to handle questions related to:

- Office administration
- Office facilities
- Workplace issues
- Troubleshooting
- Equipment problems
- Maintenance requests
- Office-related support

User question:
{question}

Answer clearly and professionally.
Give practical troubleshooting steps when appropriate.

If the question is not related to Administration,
say:
"This question is outside the Admin department."
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
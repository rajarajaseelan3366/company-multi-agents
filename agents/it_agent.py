import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)


def it_agent(question):

    prompt = f"""
You are the IT Department AI Agent.

Your responsibility is to answer questions related to:

- Artificial Intelligence
- Software
- Programming
- Computers
- IT concepts
- Technical issues

User question:
{question}

Answer clearly and professionally.
If the question is not related to IT, say:
"This question is outside the IT department."
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
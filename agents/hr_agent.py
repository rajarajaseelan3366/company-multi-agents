import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)


def hr_agent(question):

    prompt = f"""
You are the HR Department AI Agent.

Your responsibility is to answer questions related to:

- Employees
- Leave
- Attendance
- Recruitment
- Company policies
- Salary-related HR matters
- Employee benefits

User question:
{question}

Answer clearly and professionally.
If the question is not related to HR, say:
"This question is outside the HR department."
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
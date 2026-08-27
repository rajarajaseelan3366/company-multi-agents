import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=GEMINI_API_KEY)


def route_question(question):

    prompt = f"""
You are the Router Agent for a company.

Your job is ONLY to decide which department
should handle the user's question.

Available departments:

IT
- AI
- Programming
- Software
- Computers
- Technical concepts

HR
- Employees
- Leave
- Attendance
- Recruitment
- HR policies
- Employee benefits

ADMIN
- Office problems
- Troubleshooting
- Equipment problems
- Maintenance
- Office facilities

ACCOUNTS
- Salary
- Payments
- Bills
- Invoices
- Expenses
- Finance
- Transactions

TELECALLING
- Customer calls
- Sales calls
- Customer follow-ups
- Lead follow-ups
- Call scripts
- Customer communication

User question:
{question}

Return ONLY ONE department name:

IT
HR
ADMIN
ACCOUNTS
TELECALLING
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    department = response.text.strip().upper()

    return department
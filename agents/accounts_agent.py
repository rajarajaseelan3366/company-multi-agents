import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)


def accounts_agent(question):

    prompt = f"""
You are the Accounts Department AI Agent.

Your responsibility is to answer questions related to:

- Salary
- Payments
- Bills
- Invoices
- Expenses
- Finance
- Accounts
- Transactions
- Payroll-related financial questions

User question:
{question}

Answer clearly and professionally.

Do not invent financial information.
If specific company financial data is required but not provided,
ask the user to contact the Accounts Department.

If the question is not related to Accounts,
say:
"This question is outside the Accounts department."
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
import google.generativeai as genai
from config import API_KEY

# Configure Gemini API
genai.configure(api_key=API_KEY)

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")


def review_code(code):

    prompt = f"""
You are a senior software engineer and expert code reviewer.

Analyze the following code.

Return output EXACTLY in this format:

## BUG_REPORT

- List all issues found

## CODE_EXPLANATION

Explain the code in simple language within 3-5 lines.

## REFACTORED_CODE

Provide only the corrected code.
Do not include test cases.
Do not include usage examples.
Do not include extra explanations.
Keep the code concise and production-ready.

Code:
{code}
"""

    response = model.generate_content(prompt)

    return response.text
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

conversation_history = []

def chat_with_memory(user_message):

    conversation_history.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    prompt = ""

    for msg in conversation_history:
        prompt += f"{msg['role']}: {msg['content']}\n"

    response = model.generate_content(prompt)

    assistant_reply = response.text

    conversation_history.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    return assistant_reply
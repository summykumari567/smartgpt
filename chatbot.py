import google.generativeai as genai
from dotenv import load_dotenv
import os
from memory import save_chat

load_dotenv()

genai.configure(api_key=os.getenv("API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")


def ask_bot(prompt):
    response = model.generate_content(prompt)

    save_chat(prompt, response.text)

    return response.text
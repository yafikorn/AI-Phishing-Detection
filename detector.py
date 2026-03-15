from openai import OpenAI
import os
from dotenv import load_dotenv
from prompt import SYSTEM_PROMPT

load_dotenv()

# Tambahkan base_url milik Groq
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)

def analyze_message(user_input):
    # Ganti modelnya ke punya Groq, misal: llama-3.3-70b-versatile
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile", 
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ],
        temperature=0.2
    )
    return response.choices[0].message.content
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(
    api_key=os.getenv("api-key"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

res = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ]
)

print(res.choices[0].message.content)
from openai import OpenAI

client = OpenAI(
    api_key="AIzaSyAzelLEY-o3hK_FMd_mAsnJcydO4c00fnw",
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

res = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ]
)

print(res.choices[0].message.content)
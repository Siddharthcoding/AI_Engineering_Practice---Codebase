import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

prompt = "Explain how the internet works"
message = {
    "role": "user",
    "content": prompt
}
messages = [message]

# response = client.chat.completions.create(model = model, messages = messages)
# answer = response.choices[0].message.content
# print(answer)

response = client.chat.completions.create(model = model, messages = messages, stream = True)

for chunk in response:
    answer = chunk.choices[0].delta.content
    if answer:
        print(answer, end = "", flush=True)
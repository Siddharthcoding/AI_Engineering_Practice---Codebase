import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
prompt = "Suggest a name for my food company"

message_system = {
    "role": "system",
    "content": "You are a brand manager, who suggests name for new products and services in short one name"
}

# message_system = {
#     "role": "system",
#     "content": "You are a btech 1st year student"
# }

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages, temperature=2)
answer = response.choices[0].message.content

print(answer)
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
import json

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)

class Ticket(BaseModel):
    name: str
    email: str
    issue: str

schema = Ticket.model_json_schema()
response_format = {
    "type": "json_object"
}

model = "openai/gpt-oss-120b"
system_prompt = f"""
Extract the informataion from the ticket strictly based on this schema and give me a JSON object.
{schema}
"""
message_system = {
    "role": "system",
    "content": system_prompt
}

role = "user"
text = """Hello, my name is Siddharth Mishra. I purchased an iphone which is not working at all.
My address is Delhi. My email is abc@gmail.com. My contact number is 817632"""
prompt = f"""
This is a customer ticket. Please extract the personal information from this {text}
"""

message = {
    "role": role, 
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(model = model, messages = messages, response_format=response_format)

answer = response.choices[0].message.content

print(answer)

raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket)
print(ticket.name)
print(ticket.email)
print(ticket.issue)
import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
from pypdf import PdfReader
from pydantic import BaseModel
import json

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    skills: list[str] | None = None
    experience: list[str] | None = None
    achievements: list[str] | None = None

def read_pdf(pdf):
    reader = PdfReader(pdf)

    content = ""
    for page in reader.pages:
        content += page.extract_text() + "\n"

    return content

def call_LLM_stream(system_prompt, user_prompt, messages):
    message_system = {
        "role": "system",
        "content": system_prompt
    }

    message_user = {
        "role": "user",
        "content": user_prompt
    }

    messages.append(message_system)
    messages.append(message_user)

    response = client.chat.completions.create(model=model, messages = messages, stream = True)

    print("\nAssistant: ")
    answer = ""
    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            answer += content
            print(content, end="", flush=True)

    messages.append({
        "role": "assistant",
        "content": answer
    })

def call_LLM(system_prompt, user_prompt):
    message_system = {
        "role": "system",
        "content": system_prompt
    }

    message_user = {
        "role": "user",
        "content": user_prompt
    }

    response_format = {
        "type": "json_object"
    }

    messages = [message_system, message_user]

    response = client.chat.completions.create(model=model, messages = messages, response_format = response_format)
    answer = response.choices[0].message.content

    return answer

def extract_resume_json(resume):
    schema = Resume.model_json_schema()

    system_prompt = f"""
    You are an expert resume parser assistant, who specializes in extracting data from provided resume.
    The output should be only in JSON format following the given schema:
    {schema}
    Important:
    Do not invent any data.
    Give response only in the json schema mentioned.
    If any data is absent, return empty string as its value.
    """

    user_prompt = f"""
    Extract the user's information from this resume:
    {resume}
    """

    answer = call_LLM(system_prompt, user_prompt)
    raw_json = json.loads(answer)

    return raw_json

def chat(user_data, user_input):
    system_prompt = f"""
    You are an expert chat assistant who answers recruiters questions based on given user's information:
    {user_data}
    Don't invent any data
    If an information can't be found, deny it nicely rather than giving wrong information
    """

    print("Enter 'exit' to quit conversation\n")
    print("\n-------------------------------\n")

    messages = []
    
    while user_input != "exit":
        if user_input == "exit":
            break

        call_LLM_stream(system_prompt, user_input, messages)

    print("\n-------------------------------\n")

    print("\nUser: ")
    user_input = input()



def ask_LLM(user_input):

    resume_text = read_pdf("Siddharth - New Resume.pdf")
    resume_json = extract_resume_json(resume_text)

    resume = Resume(**resume_json)

    chat(resume, user_input)



import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
import time

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

job_description = """
We are hiring a Backend Python Developer.

Requirements:
- Strong in Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""

resume = """
Name: Siddharth Mishra

Experience:
3 years as a Software Developer

Skills:
Python, FastAPI, MySQL, Docker, REST APIs, Git

Projects:
Built a food delivery backend using FastAPI and MySQL.
Deployed application using Docker.
"""

def ask_llm(system_prompt, user_prompt):
    system_message = {
        "role": "system",
        "content": system_prompt
    }

    user_message = {
        "role": "user",
        "content": user_prompt
    }

    messages = [system_message, user_message]

    response = client.chat.completions.create(model = model, messages = messages)
    answer = response.choices[0].message.content

    return answer

def step1_res_extract():
    system_prompt = """
    You are a professional HR assistant. Extract the skills from the candidate's resume provided.
    Only return the skills no other information.
    Do not invent any skills by yourself.
    """

    user_prompt = f"""
    Extract the skills from this resume:
    {resume}
    """

    return ask_llm(system_prompt, user_prompt)

def step2_jd_extract():
    system_prompt = """
    You are a professional HR assistant. Extract the skills from the job desciption provided.
    Only return the skills no other information.
    Do not invent any skills by yourself.
    """

    user_prompt = f"""
    Extract the skills from this job description:
    {job_description}
    """

    return ask_llm(system_prompt, user_prompt)

def step3_match(candidate, jd):
    system_prompt = """
        You are a professional HR assistant.
        Compare the skills of the candidate and the skills required in the JD,
        and produce a final score in the range 1 and 100.
        Also produce a short verdict, whether the candidate is a good fit for the role.
    """

    user_prompt = f"""
        Compare and match the skills:
        JD:
        {jd}
        Candidate:
        {candidate}
    """

    return ask_llm(system_prompt, user_prompt)

candidate = step1_res_extract()
time.sleep(2)
jd = step2_jd_extract()
time.sleep(2)
score = step3_match(candidate, jd)

print(score)
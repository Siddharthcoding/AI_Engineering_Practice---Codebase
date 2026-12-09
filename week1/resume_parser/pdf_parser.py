import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
from pypdf import PdfReader
from pydantic import BaseModel
import json

"""
Take resume in pdf
HR will give a list of required things like, skills, experience, education, etc.
Extract these things from the resume and match against the HR list
Generate a percentage score of matching or not
"""

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

## Schema for Resume and HR Requirements

class Resume(BaseModel):
    name: str
    email: str
    phone: str
    skills: list[str]
    experience: list[dict]
    education: list[dict]

class HRRequirements(BaseModel):
    required_skills: list[str]
    required_experience: list[dict]
    required_education: list[dict]

resume_schema = Resume.model_json_schema()
hr_schema = HRRequirements.model_json_schema()

response_format = {
    "type": "json_object"
}

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

## HR Requirements and field extraction from job description

job_description = """
We are looking for a skilled software engineer with experience in Python, JavaScript, and cloud technologies. 
The ideal candidate should have a strong background in web development, database management, and DevOps practices. 
Responsibilities include developing and maintaining web applications, collaborating with cross-functional teams, and ensuring the scalability and performance of our systems. 
A bachelor's degree in Computer Science or a related field is preferred, along with excellent problem-solving skills and the ability to work in a fast-paced environment.
"""

hr_system_prompt = f"""
Extract the following information from the given text and return it in the specified JSON format.
"schema": {hr_schema}
"""

message_system_hr = {
    "role": "system",
    "content": hr_system_prompt
}

message_hr = {
    "role": "user",
    "content": job_description
}

messages_hr =[message_system_hr, message_hr]

response_hr = client.chat.completions.create(model=model, messages = messages_hr, response_format=response_format)
answer_hr = response_hr.choices[0].message.content

raw_hr_data = json.loads(answer_hr)
hr_requirements = HRRequirements(**raw_hr_data)

print("HR Requirements:")
print(raw_hr_data)

## User resume parsing 

reader = PdfReader("Siddharth - New Resume.pdf")

page = reader.pages[0]
content = page.extract_text()

resume_system_prompt = f"""
Extract the following information from the given text and return it in the specified JSON format.
"schema": {resume_schema}
"""

resume_prompt = content
message_resume_system = {
    "role": "system",
    "content": resume_system_prompt
}
message_resume_user = {
    "role": "user",
    "content": resume_prompt
}

messages_resume = [message_resume_system, message_resume_user]

response_resume = client.chat.completions.create(model=model, messages=messages_resume, response_format=response_format)
answer_resume = response_resume.choices[0].message.content

raw_resume_data = json.loads(answer_resume)
resume = Resume(**raw_resume_data)

print("Resume Data:")
print(raw_resume_data)

## Match the resume data with HR requirements and generate a match percentage score

class MatchResult(BaseModel):
    skill_match_percentage: float
    experience_match_percentage: float
    education_match_percentage: float

match_result_schema = MatchResult.model_json_schema()

match_system_prompt = f"""
Compare the following resume data and HR requirements and return the match percentage for skills, experience, and education in the specified JSON format.
"schema": {match_result_schema}
"""

message_match_system = {
    "role": "system",
    "content": match_system_prompt
}

match_prompt = f"""
Resume Data: {raw_resume_data}
HR Requirements: {raw_hr_data}
"""

message_match_user = {
    "role": "user",
    "content": match_prompt
}

messages_match = [message_match_system, message_match_user  ]

response_match = client.chat.completions.create(model=model, messages=messages_match, response_format=response_format)
answer_match = response_match.choices[0].message.content

raw_match_data = json.loads(answer_match)
match_result = MatchResult(**raw_match_data)

print("Match Result:")
print(raw_match_data)

total_match_percentage = (match_result.skill_match_percentage + match_result.experience_match_percentage + match_result.education_match_percentage) / 3
print(f"Total Match Percentage: {total_match_percentage:.2f}%")

if total_match_percentage >= 70:
    print("The candidate is a good fit for the job.")
else:   
    print("The candidate is not a good fit for the job.")



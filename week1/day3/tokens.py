import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
prompt0 ="Hi"
prompt1 = "Write a short poem about the beauty of nature."
prompt2 = "Write an essay about the importance of education."

prompts = [prompt0, prompt1, prompt2]

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt   
    }

    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages, max_tokens = 100)
    usage = response.usage

    print(f"Prompt: {prompt} --> your tokens : {usage.prompt_tokens} completion tokens : {usage.completion_tokens} total tokens : {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")
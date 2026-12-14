import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

## knowledge base
knowledge_base = {
    "age": "The age of Siddharth is 20 years",
    "net_worth": "The net worth of Siddharth is 8000"
}

## retrieval
def retrieve_info(question):
    question = question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net_worth"]
    else:
        return None

def ask_LLM(question):
    context = retrieve_info(question)
    system_prompt = f"""
    Answer in under 100 words.
    And only based on this context, do not hallucinate.
    Context: {context}
    """
    system_message = {
        "role": "system",
        "content": system_prompt
    }
    message = {
        "role": "user",
        "content": question
    }

    messages = [system_message, message]
    response = client.chat.completions.create(model = model, messages= messages)
    answer = response.choices[0].message.content

    return answer

question = "what is siddharth's age, and how do you know"
print(ask_LLM(question))
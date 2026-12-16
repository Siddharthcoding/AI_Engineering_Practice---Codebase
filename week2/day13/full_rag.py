import os
import numpy as np
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key = my_api_key)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
groq_model = "openai/gpt-oss-120b"

documents = [
    "Employees receive 24 days of paid leave per year.",
   
    "Employees work from the office on Tuesday, Wednesday and Thursday. "
    "Monday and Friday are optional work-from-home days.",
   
    "Employees receive Rs 3000 per month for gym reimbursement.",
   
    "Employees can claim Rs 2000 per month for home internet.",
   
    "Employees have a 90 day notice period."
]

document_embedding = embedding_model.encode(documents)

def cosine_similarity(a, b):
    return np.dot(a,b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

def retrieve(query_embedding):
    scores = []

    for i, document in enumerate(document_embedding):
        score = cosine_similarity(query_embedding, document)
        scores.append((score, documents[i]))

    scores.sort(reverse=True) # sorts in descending order

    return scores[0]

query = "How much vacation do I get"
query_embedding = embedding_model.encode(query)

score, context = retrieve(query_embedding)
# print(score)
# print(context)

def ask_llm(question, context):
    system_prompt = f"""
    Answer based on this context, do not hallucinate.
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
    response = client.chat.completions.create(model = groq_model, messages = messages)
    answer = response.choices[0].message.content

    return answer

print(ask_llm(query, context))
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from chatbot import ask_LLM
import json

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post('/api/chat')
async def start_chat(request: Request):
    raw_input = await request.body()
    data = json.loads(raw_input)
    ask_LLM(data["message"])
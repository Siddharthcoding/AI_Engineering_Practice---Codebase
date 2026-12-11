import os
import re
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
import json
import time

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

class ResponseClass(BaseModel):
    Thought: str
    Action_Tool: str
    Action_Input: str

schema = ResponseClass.model_json_schema()

respose_format = {
    "type": "json_object"
}

# Tools
def get_product_price(product):
    if product == 'iPhone 17':
        return 1000
    elif product == 'iPhone 15':
        return 500
    else:
        return 10

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Calculation error !"

tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}

system_prompt = f"""
You are a shopping assistant.

You have these tools: 
get_product_price(product)
calculator(expression)

IMPORTANT:
Call these tools exactly like these examples:

Action: get_product_price("iPhone 17")
Action: calculator("5000 - 1000")

Never write:
get_product_price (product = "iPhone 17")

Never write:
calculator(expression = "5000 - 1000")

Follow these rules:

1. Decide what you need to do next.
2. Call ONLY ONE tool at a time.
3. After writing an Action, STOP immediately.
4. Never guess or invent a tool result.
5. Wait until you receive an Observation.
6. Then decide your next action.
7. When the task is complete, give the final answer.

Give answer in given JSON Format:
{schema}

When finished:

Final Answer: your answer
"""

def run_agent(question):
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }, 
        {
            "role": "user",
            "content": question
        }
    ]

    for step in range(5):
        print("\n---------------------")
        print("STEP", step+1)
        print("---------------------")

        response = client.chat.completions.create(model = model, messages = messages, temperature = 0)
        answer = response.choices[0].message.content
        

        print(answer)

        # Agent has finished
        if "Final Answer" in answer:
            break

        raw_json = json.loads(answer)
        response_obj = ResponseClass(**raw_json)

        if answer:
            tool_name = response_obj.Action_Tool
            tool_input = response_obj.Action_Input

            if tool_name in tools:
                tool = tools[tool_name]
                observation = tool(tool_input)
            else:
                observation = "Tool not found"

            print("Observation: ", observation)

            # Add LLM response to memory

            messages.append({
                "role": "assistant",
                "content": answer
            })

            # Give tool response back to LLM
            messages.append({
                "role": "user",
                "content": "Observation: " + str(observation)
            })

            #To prevent rate limiting between api calls
            time.sleep(5)



prompt = """
I have 5000 rupees. What is the price of an iphone 17 ?
And how much money will I have left ?
"""

run_agent(prompt)


# router.py
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if api_key:
    print(f"Groq Key loaded OK: {api_key[:10]}...")
else:
    print("ERROR: GROQ_API_KEY not found in .env file!")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing! Check your .env file.")

client = Groq(api_key=api_key)

COMPLEX_KEYWORDS = [
    "analyze", "compare", "explain why",
    "step by step", "write code", "debug",
    "strategy", "architecture", "design",
    "difference between", "how does", "why does",
    "build", "create a program", "implement"
]

def is_complex(question: str) -> bool:
    q = question.lower()
    if len(q.split()) > 20:
        return True
    return any(keyword in q for keyword in COMPLEX_KEYWORDS)


def route_and_answer(question: str) -> dict:
    try:
        if is_complex(question):
            model      = "llama-3.3-70b-versatile"   # powerful model
            query_type = "complex"
        else:
            model      = "llama-3.1-8b-instant"      # fast model
            query_type = "simple"

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role"   : "system",
                    "content": "You are a helpful assistant. Give clear and concise answers."
                },
                {
                    "role"   : "user",
                    "content": question
                }
            ]
        )

        answer      = response.choices[0].message.content
        tokens_used = response.usage.total_tokens

        return {
            "answer"     : answer,
            "model_used" : model,
            "type"       : query_type,
            "question"   : question,
            "tokens_used": tokens_used,
            "cost_usd"   : 0.0
        }

    except Exception as e:
        return {
            "answer"     : f"ERROR: {str(e)}",
            "model_used" : "none",
            "type"       : "error",
            "question"   : question,
            "tokens_used": 0,
            "cost_usd"   : 0
        }
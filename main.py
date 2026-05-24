# main.py
# This is your FastAPI web server
# It receives questions from the browser and sends back answers

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from router import route_and_answer

# Create the FastAPI app
app = FastAPI(
    title="AI Router",
    description="Routes questions to the right AI model automatically",
    version="1.0.0"
)

# Allow browser to talk to this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# This tells FastAPI what a question looks like
class Question(BaseModel):
    text: str


# Route 1: Open the webpage
@app.get("/")
def home():
    return FileResponse("index.html")


# Route 2: Receive a question, return an answer
@app.post("/ask")
async def ask(question: Question):
    """
    POST /ask
    Body: { "text": "your question here" }
    Returns: answer, model used, type, cost
    """
    result = route_and_answer(question.text)
    return result


# Route 3: Check if server is running
@app.get("/health")
def health():
    return {"status": "running", "message": "AI Router is live!"}
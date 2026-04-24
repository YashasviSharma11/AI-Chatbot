from fastapi import FastAPI
from pydantic import BaseModel
from  backend.model import get_answer
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

@app.get("/")
def read_root():
    return {"message": " AI Chatbot is running"}

@app.post("/chat")
def chat(query: Query):
    return get_answer(query.question)
    
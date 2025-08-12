from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

# Example request body model
class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "API is running on Vercel!"}

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    # Replace with your chatbot logic
    reply = f"You said: {request.message}"
    return JSONResponse(content={"reply": reply})

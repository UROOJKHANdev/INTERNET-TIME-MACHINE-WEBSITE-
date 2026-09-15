from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from config import FRONTEND_ORIGIN
from services.chat_service import chat, create_conversation, delete_conversation, get_conversation, reset_conversation

app = FastAPI(title="The Internet Time Machine API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=[FRONTEND_ORIGIN] if FRONTEND_ORIGIN != "*" else ["*"], allow_credentials=FRONTEND_ORIGIN != "*", allow_methods=["*"], allow_headers=["*"])

class ConversationCreate(BaseModel):
    selected_year: int = Field(default=2020, ge=1990, le=2050)
    selected_category: str | None = None

class ChatRequest(BaseModel):
    conversation_id: str
    message: str = Field(min_length=1, max_length=2000)
    selected_year: int = Field(default=2020, ge=1990, le=2050)
    selected_category: str | None = None

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "internet-time-machine"}

@app.post("/api/conversations")
def create_conversation_endpoint(_: ConversationCreate):
    conversation = create_conversation()
    return {"conversation_id": conversation.conversation_id, "created_at": conversation.created_at}

@app.get("/api/conversations/{conversation_id}")
def get_conversation_endpoint(conversation_id: str):
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return {"conversation_id": conversation.conversation_id, "created_at": conversation.created_at, "messages": conversation.messages}

@app.post("/api/conversations/{conversation_id}/reset")
def reset_conversation_endpoint(conversation_id: str):
    if not get_conversation(conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found")
    conversation = reset_conversation(conversation_id)
    return {"conversation_id": conversation.conversation_id, "messages": conversation.messages}

@app.delete("/api/conversations/{conversation_id}", status_code=204)
def delete_conversation_endpoint(conversation_id: str):
    if not delete_conversation(conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found")

@app.post("/api/chat")
def chat_endpoint(request: ChatRequest):
    conversation = get_conversation(request.conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    try:
        response = chat(conversation, request.message, request.selected_year, request.selected_category)
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Transformer model unavailable: {exc}") from exc
    return {"conversation_id": conversation.conversation_id, "response": response}

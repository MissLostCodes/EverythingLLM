from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.api.deps import get_api_key, common_deps
from app.rag.chatbot import RAGChatBot

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

@router.post("/chat")
def chat(
    data: ChatRequest,
    api_key: str = Depends(get_api_key),
    _=Depends(common_deps),
):
    bot = RAGChatBot(api_key)
    answer = bot.chat(data.question)
    return {"answer": answer}

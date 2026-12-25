from fastapi import APIRouter

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.controllers.chat_controller import chat_controller

router = APIRouter(
    prefix="/chat",
    tags=["AI Tutor Chat"]
)


@router.post(
    "/ask",
    response_model=ChatResponse,
    summary="Ask the AI Tutor",
    description="Accepts a learner's question, creates or continues a conversation, generates an answer using Gemini, and stores the messages in MongoDB."
)
def ask_question(chat_data: ChatRequest):
    return chat_controller(chat_data)
from fastapi import HTTPException, status

from app.schemas.chat_schema import ChatRequest
from app.services.chat_service import process_chat


def chat_controller(chat_data: ChatRequest):

    try:
        return process_chat(chat_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to process chat request"
        )
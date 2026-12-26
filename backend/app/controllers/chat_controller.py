
import logging

from fastapi import HTTPException, status

from app.schemas.chat_schema import ChatRequest
from app.services.chat_service import process_chat

logger = logging.getLogger(__name__)


def chat_controller(chat_data: ChatRequest):
    try:
        return process_chat(chat_data)

    except ValueError as error:
        logger.warning(
            "Chat request validation failed: %s",
            str(error),
        )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    except RuntimeError as error:
        logger.error(
            "Chat processing failed: %s",
            str(error),
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(error),
        ) from error

    except Exception as error:
        logger.exception("Unexpected error while processing chat request")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to process chat request. Please try again later.",
        ) from error

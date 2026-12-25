from fastapi import HTTPException, status

from app.schemas.token_schema import (
    TokenizationRequest,
    TokenizationResponse
)
from app.services.tokenization_service import tokenize_text


def tokenize_text_controller(
    request: TokenizationRequest
):
    try:
        return tokenize_text(
            text=request.text,
            algorithm=request.algorithm
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Tokenization failed"
        )
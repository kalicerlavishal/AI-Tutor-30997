from fastapi import APIRouter

from app.schemas.token_schema import (
    TokenizationRequest,
    TokenizationResponse
)
from app.controllers.token_controller import (
    tokenize_text_controller
)

router = APIRouter(
    prefix="/tokenization",
    tags=["Tokenization"]
)


@router.post(
    "/",
    response_model=TokenizationResponse,
    summary="Perform text tokenization",
    description="Tokenizes input text using Word, Character, BPE, WordPiece, Unigram, or SentencePiece tokenization."
)
def tokenize_text(request: TokenizationRequest):
    return tokenize_text_controller(request)
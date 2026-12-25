
from typing import Literal
from pydantic import BaseModel, Field


class TokenizationRequest(BaseModel):

    text: str = Field(
        ...,
        min_length=1,
        description="Input text to tokenize"
    )

    algorithm: Literal[
        "word",
        "character",
        "bpe",
        "wordpiece",
        "unigram"
    ] = Field(
        ...,
        description="Tokenization algorithm to use"
    )


class TokenizationResponse(BaseModel):

    success: bool

    original_text: str

    algorithm: str

    tokens: list[str]

    token_count: int

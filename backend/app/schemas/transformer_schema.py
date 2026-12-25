
from typing import Literal
from pydantic import BaseModel, Field


# =====================================================
# 1. BERT - ENCODER SCHEMAS
# =====================================================

class TransformerRequest(BaseModel):

    text: str = Field(
        ...,
        min_length=1,
        description="Input text for BERT encoding"
    )


class EncoderResponse(BaseModel):

    success: bool
    original_text: str
    tokens: list[str]
    token_count: int
    embedding_dimension: int
    embedding_shape: list[int]
    inference_latency_ms: float


# =====================================================
# 2. GPT-2 - DECODER SCHEMAS
# =====================================================

class TransformerGenerationRequest(BaseModel):

    text: str = Field(
        ...,
        min_length=1,
        description="Input prompt for GPT-2"
    )

    max_new_tokens: int = Field(
        default=50,
        ge=1,
        le=200
    )

    do_sample: bool = True

    temperature: float = Field(
        default=0.7,
        gt=0
    )

    top_p: float = Field(
        default=0.9,
        gt=0,
        le=1
    )


class GenerationResponse(BaseModel):

    success: bool
    original_text: str
    generated_text: str
    generated_token_count: int
    generation_method: str
    inference_latency_ms: float


# =====================================================
# 3. mT5 - TRANSLATION SCHEMAS
# =====================================================

class TranslationRequest(BaseModel):

    text: str = Field(
        ...,
        min_length=1,
        description="Text to translate"
    )

    direction: Literal[
        "en_to_te",
        "te_to_en"
    ] = Field(
        ...,
        description="Translation direction"
    )

    max_new_tokens: int = Field(
        default=100,
        ge=1,
        le=256
    )


class TranslationResponse(BaseModel):

    success: bool
    original_text: str
    direction: str
    translated_text: str
    inference_latency_ms: float


# =====================================================
# 4. AUTOREGRESSIVE GENERATION SCHEMAS
# =====================================================

class AutoregressiveRequest(BaseModel):

    text: str = Field(
        ...,
        min_length=1,
        description="Input text for autoregressive generation"
    )

    max_new_tokens: int = Field(
        default=5,
        ge=1,
        le=100
    )


class GenerationStep(BaseModel):

    step: int
    predicted_token: str
    token_id: int
    probability: float


class AttentionMaskComparison(BaseModel):

    mask: list[list[int]]


class CausalMaskingDemonstration(BaseModel):

    sequence_length: int
    without_causal_masking: AttentionMaskComparison
    with_causal_masking: AttentionMaskComparison


class AutoregressiveResponse(BaseModel):

    success: bool
    original_text: str
    causal_masking_demonstration: CausalMaskingDemonstration
    generation_method: str
    generation_steps: list[GenerationStep]
    generated_text: str
    generated_token_count: int
    inference_latency_ms: float

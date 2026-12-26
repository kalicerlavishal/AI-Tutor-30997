
from typing import Literal, Optional

from pydantic import BaseModel, Field


# =====================================================
# 1. BERT - ENCODER
# =====================================================

class TransformerRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Enter the text to be encoded using BERT.",
        examples=["Artificial intelligence is transforming education."],
    )


class AttentionLayerDetails(BaseModel):
    layer: int
    attention_shape: list[int]
    number_of_heads: int


class EncoderResponse(BaseModel):
    success: bool
    model: str
    architecture: str
    original_text: str
    tokens: list[str]
    token_count: int
    embedding_dimension: int
    embedding_shape: list[int]
    pooled_embedding_shape: list[int]
    attention_layers: list[AttentionLayerDetails]
    inference_latency_ms: float


# =====================================================
# 2. GPT-2 - DECODER TEXT GENERATION
# =====================================================

class TransformerGenerationRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Enter the prompt from which GPT-2 should generate text.",
        examples=["Artificial intelligence is"],
    )

    max_new_tokens: int = Field(
        default=50,
        ge=1,
        le=100,
        description="Maximum number of new tokens to generate. Allowed range: 1-100.",
    )

    do_sample: bool = Field(
        default=True,
        description=(
            "Generation method: true = sampling; "
            "false = greedy decoding."
        ),
    )

    temperature: float = Field(
        default=0.7,
        gt=0,
        description=(
            "Controls randomness during sampling. Lower values produce "
            "more focused outputs; higher values produce more varied outputs. "
            "Used when do_sample=true."
        ),
    )

    top_p: float = Field(
        default=0.9,
        gt=0,
        le=1,
        description=(
            "Nucleus sampling probability threshold. "
            "Allowed range: greater than 0 and up to 1. "
            "Used when do_sample=true."
        ),
    )


class GenerationResponse(BaseModel):
    success: bool
    model: str
    architecture: str
    task: str
    original_text: str
    generated_text: str
    input_token_count: int
    generated_token_count: int
    generation_method: str
    inference_latency_ms: float


# =====================================================
# 3. FLAN-T5 - SEQUENCE-TO-SEQUENCE GENERATION
# =====================================================

class Seq2SeqGenerationRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description=(
            "Enter an instruction or task for FLAN-T5. "
            "Examples: explain a concept, summarize text, answer a question, "
            "or transform text."
        ),
        examples=[
            "Explain how artificial intelligence works with an example."
        ],
    )

    max_new_tokens: int = Field(
        default=100,
        ge=1,
        le=100,
        description="Maximum number of generated tokens. Allowed range: 1-100.",
    )


class Seq2SeqGenerationResponse(BaseModel):
    success: bool
    model: str
    architecture: str
    task: str
    original_text: str
    generated_text: str
    input_token_count: int
    generated_token_count: int
    generation_method: str
    inference_latency_ms: float


# =====================================================
# 4. mT5 - MULTILINGUAL TRANSLATION
# =====================================================

class TranslationRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Enter the text that needs to be translated.",
        examples=["Artificial intelligence is transforming education."],
    )

    source_language: str = Field(
        ...,
        min_length=1,
        description=(
            "Source language. Configured options: English, Hindi, Telugu, "
            "Tamil, Kannada, Malayalam, Marathi, Spanish, Chinese, Arabic, "
            "Russian and Afrikaans. Verify checkpoint support and quality."
        ),
        examples=["English"],
    )

    target_language: str = Field(
        ...,
        min_length=1,
        description=(
            "Target language. Configured options: English, Hindi, Telugu, "
            "Tamil, Kannada, Malayalam, Marathi, Spanish, Chinese, Arabic, "
            "Russian and Afrikaans. Verify checkpoint support and quality."
        ),
        examples=["Telugu"],
    )

    max_new_tokens: int = Field(
        default=100,
        ge=1,
        le=100,
        description="Maximum number of translation tokens. Allowed range: 1-100.",
    )


class TranslationResponse(BaseModel):
    success: bool
    model: str
    architecture: str
    task: str
    original_text: str
    source_language: str
    target_language: str
    translated_text: str
    input_token_count: int
    generated_token_count: int
    generation_method: str
    num_beams: int
    inference_latency_ms: float


# =====================================================
# 5. GPT-2 - AUTOREGRESSIVE GENERATION
# =====================================================

class AutoregressiveRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Enter the initial prompt for autoregressive generation.",
        examples=["Artificial intelligence is"],
    )

    max_new_tokens: int = Field(
        default=5,
        ge=1,
        le=100,
        description="Maximum number of tokens to generate. Allowed range: 1-100.",
    )

    strategy: Literal[
        "greedy",
        "random",
        "temperature",
        "top_k",
        "top_p",
        "beam_search",
    ] = Field(
        default="greedy",
        description=(
            "Select one decoding strategy: "
            "greedy = highest-probability token; "
            "random = sampling from the full vocabulary; "
            "temperature = temperature-scaled sampling; "
            "top_k = sampling from the top K tokens; "
            "top_p = nucleus sampling; "
            "beam_search = search using multiple candidate sequences."
        ),
    )

    temperature: float = Field(
        default=1.0,
        gt=0,
        description=(
            "Temperature for the temperature strategy. "
            "Lower values make sampling more focused; higher values "
            "increase randomness. Used when strategy=temperature."
        ),
    )

    top_k: int = Field(
        default=50,
        ge=1,
        le=1000,
        description=(
            "Number of highest-probability tokens considered during "
            "Top-K sampling. Used when strategy=top_k."
        ),
    )

    top_p: float = Field(
        default=0.9,
        gt=0,
        le=1,
        description=(
            "Cumulative probability threshold for nucleus sampling. "
            "Allowed range: greater than 0 and up to 1. "
            "Used when strategy=top_p."
        ),
    )

    num_beams: int = Field(
        default=3,
        ge=2,
        le=10,
        description=(
            "Number of candidate sequences maintained during Beam Search. "
            "Allowed range: 2-10. Used when strategy=beam_search."
        ),
    )


class GenerationStep(BaseModel):
    step: int
    predicted_token: str
    token_id: int
    probability: float


class CausalMaskingDemonstration(BaseModel):
    sequence_length: int
    without_causal_masking: list[list[int]]
    with_causal_masking: list[list[int]]
    explanation: str


class GenerationParameters(BaseModel):
    temperature: Optional[float] = None
    top_k: Optional[int] = None
    top_p: Optional[float] = None


class AutoregressiveResponse(BaseModel):
    success: bool
    model: str
    architecture: str
    original_text: str
    strategy: str
    causal_masking_demonstration: CausalMaskingDemonstration
    generated_text: str
    generated_token_count: int
    inference_latency_ms: float
    generation_steps: list[GenerationStep] = Field(
        default_factory=list
    )
    generation_parameters: Optional[GenerationParameters] = None
    note: Optional[str] = None

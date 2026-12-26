
import logging

from fastapi import APIRouter, HTTPException, status

from app.controllers.transformer_controller import (
    encoder_controller,
    decoder_controller,
    seq2seq_generation_controller,
    translation_controller,
    autoregressive_controller,
)

from app.schemas.transformer_schema import (
    TransformerRequest,
    TransformerGenerationRequest,
    Seq2SeqGenerationRequest,
    TranslationRequest,
    AutoregressiveRequest,
    EncoderResponse,
    GenerationResponse,
    Seq2SeqGenerationResponse,
    TranslationResponse,
    AutoregressiveResponse,
)

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/transformer",
    tags=["Transformer"],
)


# =====================================================
# COMMON ERROR HANDLER
# =====================================================

def handle_transformer_error(error: Exception, operation: str):
    if isinstance(error, ValueError):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    logger.error(
        "%s failed: %s",
        operation,
        str(error),
        exc_info=True,
    )

    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail=f"{operation} failed. Please try again.",
    ) from error


# =====================================================
# 1. BERT - ENCODER
# =====================================================

@router.post(
    "/encoder",
    response_model=EncoderResponse,
    summary="BERT Encoder - Text Encoding",
    description="""
    **Architecture:** Encoder-only Transformer

    **Model:** bert-base-uncased

    **Purpose:**
    Demonstrates tokenization, contextual embeddings and
    attention-layer information using BERT.

    **Input:**
    Any non-empty English text.

    **Output:**
    - Tokens and token count
    - Embedding dimension and shape
    - Pooled embedding shape
    - Attention-layer information
    - Inference latency

    **Suggested test:**
    Artificial intelligence is transforming education.
    """,
)
def bert_encoder(request: TransformerRequest):
    try:
        return encoder_controller(text=request.text)

    except Exception as error:
        handle_transformer_error(error, "BERT encoding")


# =====================================================
# 2. GPT-2 - DECODER TEXT GENERATION
# =====================================================

@router.post(
    "/decoder",
    response_model=GenerationResponse,
    summary="GPT-2 Decoder - Text Generation",
    description="""
    **Architecture:** Decoder-only Transformer

    **Model:** GPT-2

    **Purpose:**
    Demonstrates autoregressive text generation.

    **Available generation methods:**

    1. **Sampling**
       - Set `do_sample=true`.
       - Uses `temperature` and `top_p`.
       - Example: temperature=0.7, top_p=0.9.

    2. **Greedy Decoding**
       - Set `do_sample=false`.
       - Selects the highest-probability next token.

    **Parameters:**

    - `max_new_tokens`: 1-100.
    - `do_sample`: true or false.
    - `temperature`: greater than 0.
    - `top_p`: greater than 0 and up to 1.

    **Suggested comparison:**
    Submit the same prompt once with do_sample=true and
    once with do_sample=false.
    """,
)
def gpt2_decoder(request: TransformerGenerationRequest):
    try:
        return decoder_controller(
            text=request.text,
            max_new_tokens=request.max_new_tokens,
            do_sample=request.do_sample,
            temperature=request.temperature,
            top_p=request.top_p,
        )

    except Exception as error:
        handle_transformer_error(error, "GPT-2 text generation")


# =====================================================
# 3. FLAN-T5 - ENCODER-DECODER TEXT GENERATION
# =====================================================

@router.post(
    "/seq2seq-generate",
    response_model=Seq2SeqGenerationResponse,
    summary="FLAN-T5 - Encoder-Decoder Text Generation",
    description="""
    **Architecture:** Encoder-decoder Transformer

    **Model:** google/flan-t5-small

    **Purpose:**
    Demonstrates instruction-based text-to-text generation.

    **Suggested tasks to test:**

    1. Text generation.
    2. Question answering.
    3. Text summarization.
    4. Concept explanation.
    5. Text transformation.

    **Example inputs:**

    - Explain how artificial intelligence works with an example.
    - Summarize the following paragraph: [your paragraph].
    - What is the difference between AI and machine learning?
    - Translate English to French: Good morning.

    **Parameters:**

    - `max_new_tokens`: 1-100.

    **Generation method:** Beam Search with 4 beams.
    """,
)
def flan_t5_generation(request: Seq2SeqGenerationRequest):
    try:
        return seq2seq_generation_controller(
            text=request.text,
            max_new_tokens=request.max_new_tokens,
        )

    except Exception as error:
        handle_transformer_error(
            error,
            "FLAN-T5 text generation",
        )


# =====================================================
# 4. mT5 - MULTILINGUAL TRANSLATION
# =====================================================

@router.post(
    "/translate",
    response_model=TranslationResponse,
    summary="mT5 - Multilingual Translation",
    description="""
    **Architecture:** Encoder-decoder Transformer

    **Model:** Gunal13/mt5-small-11lang

    **Purpose:**
    Demonstrates multilingual sequence-to-sequence translation.

    **Configured language options:**

    - English
    - Hindi
    - Telugu
    - Tamil
    - Kannada
    - Malayalam
    - Marathi
    - Spanish
    - Chinese
    - Arabic
    - Russian
    - Afrikaans

    **Supported translation directions in this implementation:**

    - English to a configured target language.
    - A configured source language to English.

    **Not supported:**
    Direct translation between two non-English languages.

    **Generation method:**
    Beam Search.

    **Beam width:** 4 (fixed in the service).

    **Parameters:**

    - `source_language`: Select a configured source language.
    - `target_language`: Select a configured target language.
    - `max_new_tokens`: 1-100.

    **Example 1: English to Telugu**

    source_language = English
    target_language = Telugu

    **Example 2: Hindi to English**

    source_language = Hindi
    target_language = English

    **Example 3: English to Tamil**

    source_language = English
    target_language = Tamil

    **Note:** The configured language list is an application
    allowlist. Verify actual language support and translation
    quality against the selected checkpoint.
    """,
)
def mt5_translation(request: TranslationRequest):
    try:
        return translation_controller(
            text=request.text,
            source_language=request.source_language,
            target_language=request.target_language,
            max_new_tokens=request.max_new_tokens,
        )

    except Exception as error:
        handle_transformer_error(error, "mT5 translation")


# =====================================================
# 5. GPT-2 - AUTOREGRESSIVE GENERATION
# =====================================================

@router.post(
    "/autoregressive",
    response_model=AutoregressiveResponse,
    summary="GPT-2 - Autoregressive Decoding Strategies",
    description="""
    **Architecture:** Decoder-only Autoregressive Transformer

    **Model:** GPT-2

    **Purpose:**
    Demonstrates next-token prediction and compares six
    decoding strategies.

    **Select one strategy using the `strategy` field:**

    **1. Greedy Decoding**
    - Value: `greedy`
    - Selects the highest-probability next token.

    **2. Random Sampling**
    - Value: `random`
    - Randomly samples from the complete vocabulary.

    **3. Temperature Sampling**
    - Value: `temperature`
    - Uses the `temperature` parameter.
    - Lower temperature produces more focused sampling.
    - Higher temperature increases randomness.

    **4. Top-K Sampling**
    - Value: `top_k`
    - Uses the `top_k` parameter.
    - Example: top_k=50.
    - Samples from the K highest-probability tokens.

    **5. Top-P / Nucleus Sampling**
    - Value: `top_p`
    - Uses the `top_p` parameter.
    - Example: top_p=0.9.
    - Samples from the smallest token set whose cumulative
      probability reaches the specified threshold.

    **6. Beam Search**
    - Value: `beam_search`
    - Uses the `num_beams` parameter.
    - Allowed beam width: 2-10.
    - Example: num_beams=3.
    - Maintains multiple candidate sequences.

    **Common parameter:**

    - `max_new_tokens`: 1-100.

    **Suggested testing sequence:**

    1. Keep the input text identical.
    2. Test strategy=greedy.
    3. Test strategy=random.
    4. Test strategy=temperature with temperature=0.7.
    5. Test strategy=top_k with top_k=50.
    6. Test strategy=top_p with top_p=0.9.
    7. Test strategy=beam_search with num_beams=3.

    Compare the generated text, token probabilities, token count
    and inference latency.

    **Important distinction:**

    Causal masking is part of GPT-2's attention architecture.
    The six decoding strategies control how the next token is selected.
    They are not six different attention masks.

    **Note:** For beam search, individual greedy next-token
    probabilities are not reported by this implementation.
    """,
)
def autoregressive_generation(request: AutoregressiveRequest):
    try:
        return autoregressive_controller(
            text=request.text,
            max_new_tokens=request.max_new_tokens,
            strategy=request.strategy,
            temperature=request.temperature,
            top_k=request.top_k,
            top_p=request.top_p,
            num_beams=request.num_beams,
        )

    except Exception as error:
        handle_transformer_error(
            error,
            "Autoregressive generation",
        )

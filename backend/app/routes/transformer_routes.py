
from fastapi import APIRouter, HTTPException

from app.controllers.transformer_controller import (
    encoder_controller,
    decoder_controller,
    translation_controller,
    autoregressive_controller
)

from app.schemas.transformer_schema import (
    TransformerRequest,
    TransformerGenerationRequest,
    TranslationRequest,
    AutoregressiveRequest,
    EncoderResponse,
    GenerationResponse,
    TranslationResponse,
    AutoregressiveResponse
)


router = APIRouter(
    prefix="/transformer",
    tags=["Transformer"]
)


# =====================================================
# 1. BERT - ENCODER ENDPOINT
# =====================================================

@router.post(
    "/encoder",
    response_model=EncoderResponse,
    summary="BERT Encoder",
    description="Generate contextual embeddings using BERT."
)
def bert_encoder(request: TransformerRequest):

    try:
        return encoder_controller(
            text=request.text
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process BERT input"
        )


# =====================================================
# 2. GPT-2 - DECODER ENDPOINT
# =====================================================

@router.post(
    "/decoder",
    response_model=GenerationResponse,
    summary="GPT-2 Decoder",
    description="Generate text using GPT-2 with configurable sampling."
)
def gpt2_decoder(request: TransformerGenerationRequest):

    try:
        return decoder_controller(
            text=request.text,
            max_new_tokens=request.max_new_tokens,
            do_sample=request.do_sample,
            temperature=request.temperature,
            top_p=request.top_p
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate text using GPT-2"
        )


# =====================================================
# 3. mT5 - ENCODER-DECODER TRANSLATION ENDPOINT
# =====================================================

@router.post(
    "/translate",
    response_model=TranslationResponse,
    summary="English and Telugu Translation",
    description=(
        "Translate English to Telugu or Telugu to English "
        "using the mT5 model."
    )
)
def translate_text(request: TranslationRequest):

    try:
        return translation_controller(
            text=request.text,
            direction=request.direction,
            max_new_tokens=request.max_new_tokens
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to translate text using mT5"
        )


# =====================================================
# 4. AUTOREGRESSIVE GENERATION WITH CAUSAL MASKING
# =====================================================

@router.post(
    "/autoregressive",
    response_model=AutoregressiveResponse,
    summary="Autoregressive Generation with Causal Masking",
    description=(
        "Compare attention without causal masking and with "
        "causal masking, followed by step-by-step GPT-2 "
        "autoregressive next-token generation."
    )
)
def autoregressive_generation(request: AutoregressiveRequest):

    try:
        return autoregressive_controller(
            text=request.text,
            max_new_tokens=request.max_new_tokens
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to demonstrate autoregressive generation"
        )

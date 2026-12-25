
from app.services.transformer_service import (
    encode_text,
    generate_text,
    translate_text,
    demonstrate_autoregressive_generation
)


# =====================================================
# 1. BERT - ENCODER CONTROLLER
# =====================================================

def encoder_controller(text: str):

    try:
        return encode_text(text)

    except Exception as e:
        raise ValueError(
            f"BERT encoding failed: {str(e)}"
        )


# =====================================================
# 2. GPT-2 - DECODER CONTROLLER
# =====================================================

def decoder_controller(
    text: str,
    max_new_tokens: int = 50,
    do_sample: bool = True,
    temperature: float = 0.7,
    top_p: float = 0.9
):

    try:
        return generate_text(
            text=text,
            max_new_tokens=max_new_tokens,
            do_sample=do_sample,
            temperature=temperature,
            top_p=top_p
        )

    except Exception as e:
        raise ValueError(
            f"GPT-2 generation failed: {str(e)}"
        )


# =====================================================
# 3. mT5 - ENCODER-DECODER TRANSLATION CONTROLLER
# =====================================================

def translation_controller(
    text: str,
    direction: str,
    max_new_tokens: int = 100
):

    try:
        return translate_text(
            text=text,
            direction=direction,
            max_new_tokens=max_new_tokens
        )

    except Exception as e:
        raise ValueError(
            f"mT5 translation failed: {str(e)}"
        )


# =====================================================
# 4. AUTOREGRESSIVE GENERATION WITH CAUSAL MASKING
# =====================================================

def autoregressive_controller(
    text: str,
    max_new_tokens: int = 5
):

    try:
        return demonstrate_autoregressive_generation(
            text=text,
            max_new_tokens=max_new_tokens
        )

    except Exception as e:
        raise ValueError(
            f"Autoregressive generation failed: {str(e)}"
        )

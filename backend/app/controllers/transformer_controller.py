
import logging

from app.services.transformer_service import (
    encode_text,
    generate_text,
    seq2seq_generate,
    translate_text,
    demonstrate_autoregressive_generation,
)

logger = logging.getLogger(__name__)


# =====================================================
# 1. BERT - ENCODER CONTROLLER
# =====================================================

def encoder_controller(text: str):
    try:
        return encode_text(text)

    except ValueError:
        raise

    except Exception as error:
        logger.exception("BERT encoding failed")
        raise RuntimeError(
            "BERT encoding failed. Please try again."
        ) from error


# =====================================================
# 2. GPT-2 - DECODER TEXT GENERATION CONTROLLER
# =====================================================

def decoder_controller(
    text: str,
    max_new_tokens: int = 50,
    do_sample: bool = True,
    temperature: float = 0.7,
    top_p: float = 0.9,
):
    try:
        return generate_text(
            text=text,
            max_new_tokens=max_new_tokens,
            do_sample=do_sample,
            temperature=temperature,
            top_p=top_p,
        )

    except ValueError:
        raise

    except Exception as error:
        logger.exception("GPT-2 text generation failed")
        raise RuntimeError(
            "GPT-2 text generation failed. Please try again."
        ) from error


# =====================================================
# 3. FLAN-T5 - SEQUENCE-TO-SEQUENCE GENERATION CONTROLLER
# =====================================================

def seq2seq_generation_controller(
    text: str,
    max_new_tokens: int = 100,
):
    try:
        return seq2seq_generate(
            text=text,
            max_new_tokens=max_new_tokens,
        )

    except ValueError:
        raise

    except Exception as error:
        logger.exception("FLAN-T5 text generation failed")
        raise RuntimeError(
            "FLAN-T5 text generation failed. Please try again."
        ) from error


# =====================================================
# 4. mT5 - MULTILINGUAL TRANSLATION CONTROLLER
# =====================================================

def translation_controller(
    text: str,
    source_language: str,
    target_language: str,
    max_new_tokens: int = 100,
):
    try:
        return translate_text(
            text=text,
            source_language=source_language,
            target_language=target_language,
            max_new_tokens=max_new_tokens,
        )

    except ValueError:
        raise

    except Exception as error:
        logger.exception("mT5 translation failed")
        raise RuntimeError(
            "mT5 translation failed. Please try again."
        ) from error


# =====================================================
# 5. GPT-2 - AUTOREGRESSIVE GENERATION CONTROLLER
# =====================================================

def autoregressive_controller(
    text: str,
    max_new_tokens: int = 5,
    strategy: str = "greedy",
    temperature: float = 1.0,
    top_k: int = 50,
    top_p: float = 0.9,
    num_beams: int = 3,
):
    try:
        return demonstrate_autoregressive_generation(
            text=text,
            max_new_tokens=max_new_tokens,
            strategy=strategy,
            temperature=temperature,
            top_k=top_k,
            top_p=top_p,
            num_beams=num_beams,
        )

    except ValueError:
        raise

    except Exception as error:
        logger.exception("Autoregressive generation failed")
        raise RuntimeError(
            "Autoregressive generation failed. Please try again."
        ) from error

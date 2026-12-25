
import time
import threading
import torch

from transformers import (
    AutoTokenizer,
    AutoModel,
    AutoModelForCausalLM,
    AutoModelForSeq2SeqLM
)


# =====================================================
# DEVICE CONFIGURATION
# =====================================================

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


# =====================================================
# MODEL NAMES
# =====================================================

BERT_MODEL_NAME = "bert-base-uncased"
GPT2_MODEL_NAME = "gpt2"
TRANSLATION_MODEL_NAME = "Gunal13/mt5-small-11lang"


# =====================================================
# LAZY MODEL STORAGE
# =====================================================

bert_tokenizer = None
bert_model = None

gpt2_tokenizer = None
gpt2_model = None

translation_tokenizer = None
translation_model = None

bert_lock = threading.Lock()
gpt2_lock = threading.Lock()
translation_lock = threading.Lock()


# =====================================================
# 1. LOAD BERT ONLY WHEN REQUIRED
# =====================================================

def load_bert():

    global bert_tokenizer, bert_model

    if bert_model is None:

        with bert_lock:

            if bert_model is None:

                bert_tokenizer = AutoTokenizer.from_pretrained(
                    BERT_MODEL_NAME
                )

                bert_model = AutoModel.from_pretrained(
                    BERT_MODEL_NAME
                ).to(DEVICE)

                bert_model.eval()

    return bert_tokenizer, bert_model


# =====================================================
# 2. LOAD GPT-2 ONLY WHEN REQUIRED
# =====================================================

def load_gpt2():

    global gpt2_tokenizer, gpt2_model

    if gpt2_model is None:

        with gpt2_lock:

            if gpt2_model is None:

                gpt2_tokenizer = AutoTokenizer.from_pretrained(
                    GPT2_MODEL_NAME
                )

                gpt2_model = AutoModelForCausalLM.from_pretrained(
                    GPT2_MODEL_NAME
                ).to(DEVICE)

                gpt2_model.eval()

                gpt2_tokenizer.pad_token = (
                    gpt2_tokenizer.eos_token
                )

    return gpt2_tokenizer, gpt2_model


# =====================================================
# 3. LOAD mT5 ONLY WHEN REQUIRED
# =====================================================

def load_translation():

    global translation_tokenizer, translation_model

    if translation_model is None:

        with translation_lock:

            if translation_model is None:

                translation_tokenizer = AutoTokenizer.from_pretrained(
                    TRANSLATION_MODEL_NAME
                )

                translation_model = AutoModelForSeq2SeqLM.from_pretrained(
                    TRANSLATION_MODEL_NAME
                ).to(DEVICE)

                translation_model.eval()

    return translation_tokenizer, translation_model


# =====================================================
# 4. BERT - ENCODER MODEL
# =====================================================

def encode_text(text: str):

    if not text.strip():
        raise ValueError("Input text cannot be empty")

    tokenizer, model = load_bert()

    start_time = time.time()

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    with torch.no_grad():
        outputs = model(**inputs)

    embeddings = outputs.last_hidden_state

    inference_latency = round(
        (time.time() - start_time) * 1000,
        2
    )

    return {
        "success": True,
        "original_text": text,
        "tokens": tokenizer.convert_ids_to_tokens(
            inputs["input_ids"][0].tolist()
        ),
        "token_count": inputs["input_ids"].shape[1],
        "embedding_dimension": embeddings.shape[-1],
        "embedding_shape": list(embeddings.shape),
        "inference_latency_ms": inference_latency
    }


# =====================================================
# 5. GPT-2 - DECODER MODEL
# =====================================================

def generate_text(
    text: str,
    max_new_tokens: int = 50,
    do_sample: bool = True,
    temperature: float = 0.7,
    top_p: float = 0.9
):

    if not text.strip():
        raise ValueError("Input text cannot be empty")

    if max_new_tokens < 1 or max_new_tokens > 200:
        raise ValueError("max_new_tokens must be between 1 and 200")

    if temperature <= 0:
        raise ValueError("Temperature must be greater than zero")

    if not 0 < top_p <= 1:
        raise ValueError("top_p must be between 0 and 1")

    tokenizer, model = load_gpt2()

    start_time = time.time()

    inputs = tokenizer(
        text,
        return_tensors="pt"
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=do_sample,
            temperature=temperature,
            top_p=top_p,
            pad_token_id=tokenizer.eos_token_id
        )

    generated_text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    generated_token_count = (
        outputs.shape[1] - inputs["input_ids"].shape[1]
    )

    inference_latency = round(
        (time.time() - start_time) * 1000,
        2
    )

    return {
        "success": True,
        "original_text": text,
        "generated_text": generated_text,
        "generated_token_count": generated_token_count,
        "generation_method": (
            "sampling" if do_sample else "greedy"
        ),
        "inference_latency_ms": inference_latency
    }


# =====================================================
# 6. mT5 - TRANSLATION MODEL
# =====================================================

def translate_text(
    text: str,
    direction: str,
    max_new_tokens: int = 100
):

    if not text.strip():
        raise ValueError("Input text cannot be empty")

    if direction == "te_to_en":
        input_text = f"translate Telugu to English: {text}"

    elif direction == "en_to_te":
        input_text = f"translate English to Telugu: {text}"

    else:
        raise ValueError("Unsupported translation direction")

    tokenizer, model = load_translation()

    start_time = time.time()

    inputs = tokenizer(
        input_text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            num_beams=4,
            early_stopping=True
        )

    translated_text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    inference_latency = round(
        (time.time() - start_time) * 1000,
        2
    )

    return {
        "success": True,
        "original_text": text,
        "direction": direction,
        "translated_text": translated_text,
        "inference_latency_ms": inference_latency
    }


# =====================================================
# 7. GPT-2 - AUTOREGRESSIVE GENERATION
# =====================================================

def demonstrate_autoregressive_generation(
    text: str,
    max_new_tokens: int = 5
):

    if not text.strip():
        raise ValueError("Input text cannot be empty")

    if max_new_tokens < 1 or max_new_tokens > 100:
        raise ValueError("max_new_tokens must be between 1 and 100")

    tokenizer, model = load_gpt2()

    start_time = time.time()

    inputs = tokenizer(
        text,
        return_tensors="pt"
    )

    input_ids = inputs["input_ids"].to(DEVICE)

    sequence_length = input_ids.shape[1]

    unrestricted_mask = torch.ones(
        (sequence_length, sequence_length),
        dtype=torch.int64
    )

    causal_mask = torch.tril(
        unrestricted_mask
    )

    generated_ids = input_ids.clone()

    generation_steps = []

    for step in range(max_new_tokens):

        attention_mask = torch.ones_like(
            generated_ids
        )

        with torch.no_grad():
            outputs = model(
                input_ids=generated_ids,
                attention_mask=attention_mask
            )

        next_token_logits = outputs.logits[:, -1, :]

        probabilities = torch.softmax(
            next_token_logits,
            dim=-1
        )

        next_token_id = torch.argmax(
            probabilities,
            dim=-1,
            keepdim=True
        )

        token_id = next_token_id.item()

        predicted_token = tokenizer.decode(
            [token_id]
        )

        token_probability = probabilities[
            0, token_id
        ].item()

        generation_steps.append({
            "step": step + 1,
            "predicted_token": predicted_token,
            "token_id": token_id,
            "probability": round(
                token_probability, 6
            )
        })

        generated_ids = torch.cat(
            [generated_ids, next_token_id],
            dim=-1
        )

        if token_id == tokenizer.eos_token_id:
            break

    generated_text = tokenizer.decode(
        generated_ids[0],
        skip_special_tokens=True
    )

    inference_latency = round(
        (time.time() - start_time) * 1000,
        2
    )

    return {
        "success": True,
        "original_text": text,
        "causal_masking_demonstration": {
            "sequence_length": sequence_length,
            "without_causal_masking": {
                "mask": unrestricted_mask.tolist()
            },
            "with_causal_masking": {
                "mask": causal_mask.tolist()
            }
        },
        "generation_method": "greedy",
        "generation_steps": generation_steps,
        "generated_text": generated_text,
        "generated_token_count": len(generation_steps),
        "inference_latency_ms": inference_latency
    }

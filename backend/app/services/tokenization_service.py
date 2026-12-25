
from transformers import (
    GPT2Tokenizer,
    BertTokenizer,
    XLMRobertaTokenizer
)


# =====================================================
# 1. LOAD PRETRAINED TOKENIZERS ONCE
# =====================================================

# GPT-2 BPE
bpe_tokenizer = GPT2Tokenizer.from_pretrained(
    "gpt2"
)

# BERT WordPiece
wordpiece_tokenizer = BertTokenizer.from_pretrained(
    "bert-base-uncased"
)

# XLM-RoBERTa SentencePiece Unigram
unigram_tokenizer = XLMRobertaTokenizer.from_pretrained(
    "xlm-roberta-base"
)


# =====================================================
# 2. TOKENIZATION SERVICE
# =====================================================

def tokenize_text(text: str, algorithm: str):

    if not text.strip():
        raise ValueError("Input text cannot be empty")

    if algorithm == "word":

        tokens = text.split()

    elif algorithm == "character":

        tokens = list(text)

    elif algorithm == "bpe":

        tokens = bpe_tokenizer.tokenize(text)

    elif algorithm == "wordpiece":

        tokens = wordpiece_tokenizer.tokenize(text)

    elif algorithm == "unigram":

        tokens = unigram_tokenizer.tokenize(text)

    else:

        raise ValueError(
            "Unsupported tokenization algorithm"
        )

    return {
        "success": True,
        "original_text": text,
        "algorithm": algorithm,
        "tokens": tokens,
        "token_count": len(tokens)
    }

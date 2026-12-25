
from sentence_transformers import SentenceTransformer
import torch


# ============================================================
# 1. EMBEDDING MODEL CONFIGURATION
# ============================================================

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

EMBEDDING_DIMENSION = 384

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


# ============================================================
# 2. LOAD HUGGING FACE EMBEDDING MODEL
# ============================================================

embedding_model = None


def get_embedding_model():
    """
    Loads the pretrained Hugging Face embedding model.

    The model is loaded only once and reused for subsequent
    document and query embedding operations.
    """

    global embedding_model

    if embedding_model is None:

        embedding_model = SentenceTransformer(
            EMBEDDING_MODEL_NAME,
            device=DEVICE
        )

    return embedding_model


# ============================================================
# 3. GENERATE DOCUMENT EMBEDDINGS
# ============================================================

def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Generates vector embeddings for multiple document chunks.

    Args:
        texts: List of document text chunks.

    Returns:
        List of normalized 384-dimensional embeddings.
    """

    if not texts:
        raise ValueError("Text list cannot be empty.")

    if not all(isinstance(text, str) and text.strip() for text in texts):
        raise ValueError(
            "All document chunks must contain non-empty text."
        )

    try:

        model = get_embedding_model()

        embeddings = model.encode(
            texts,
            batch_size=32,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings.tolist()

    except Exception as e:

        raise RuntimeError(
            f"Document embedding generation failed: {str(e)}"
        )


# ============================================================
# 4. GENERATE USER QUERY EMBEDDING
# ============================================================

def generate_query_embedding(text: str) -> list[float]:
    """
    Generates an embedding for a user's question.

    Uses the same pretrained model and normalization
    configuration as document embedding generation.
    """

    if not text or not text.strip():
        raise ValueError("Query text cannot be empty.")

    try:

        model = get_embedding_model()

        embedding = model.encode(
            text,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding.tolist()

    except Exception as e:

        raise RuntimeError(
            f"Query embedding generation failed: {str(e)}"
        )


# ============================================================
# 5. GET EMBEDDING MODEL INFORMATION
# ============================================================

def get_embedding_model_info():
    """
    Returns information about the configured embedding model.
    """

    return {
        "model": EMBEDDING_MODEL_NAME,
        "embedding_dimension": EMBEDDING_DIMENSION,
        "device": DEVICE,
        "normalization": True
    }

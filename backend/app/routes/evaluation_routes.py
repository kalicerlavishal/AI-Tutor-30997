from fastapi import APIRouter

from app.schemas.evaluation_schema import (
    RAGEvaluationRequest
)

from app.controllers.evaluation_controller import (
    run_rag_evaluation_controller,
    get_evaluation_chunks_controller
)


router = APIRouter(
    prefix="/evaluation",
    tags=["RAG Evaluation"]
)


# ============================================================
# 1. GET DOCUMENT CHUNKS
# ============================================================

@router.get(
    "/chunks/{document_id}",
    summary="Get document chunks for evaluation",
    description=(
        "Returns the stored chunk IDs, text, filename and page number "
        "for a document. Use this endpoint to identify the ground-truth "
        "relevant chunk IDs before running RAG retrieval evaluation."
    )
)
def get_document_chunks(document_id: str):
    return get_evaluation_chunks_controller(
        document_id
    )


# ============================================================
# 2. RUN RAG EVALUATION
# ============================================================

@router.post(
    "/run",
    summary="Run RAG retrieval evaluation",
    description=(
        "Evaluates retrieval quality using Precision@K, Recall@K, "
        "Mean Reciprocal Rank (MRR), NDCG@K and retrieval latency. "
        "Provide each question with its expected relevant chunk IDs."
    )
)
def run_evaluation(request: RAGEvaluationRequest):
    return run_rag_evaluation_controller(
        request
    )
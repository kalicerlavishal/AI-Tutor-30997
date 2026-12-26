
from pydantic import BaseModel, Field
from typing import Optional


# ============================================================
# 1. EVALUATION QUESTION
# ============================================================

class EvaluationQuestion(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        description="Question to evaluate against the uploaded document."
    )

    relevant_chunk_ids: list[str] = Field(
        ...,
        min_length=1,
        description="Ground-truth chunk IDs containing the expected answer."
    )


# ============================================================
# 2. EVALUATION REQUEST
# ============================================================

class RAGEvaluationRequest(BaseModel):

    document_id: Optional[str] = Field(
        default=None,
        description="Optional document ID. If omitted, searches across all uploaded documents."
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10,
        description="Number of chunks to retrieve for each question."
    )

    questions: list[EvaluationQuestion] = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Evaluation questions with their ground-truth relevant chunk IDs."
    )


# ============================================================
# 3. RETRIEVED CHUNK DETAILS
# ============================================================

class RetrievedEvaluationChunk(BaseModel):

    chunk_id: str

    document_id: str

    filename: str

    page_number: Optional[int] = None

    content: str

    similarity_score: Optional[float] = None

    is_relevant: bool = Field(
        description="Indicates whether this retrieved chunk is present in the ground-truth relevant chunk IDs."
    )


# ============================================================
# 4. INDIVIDUAL QUESTION EVALUATION RESULT
# ============================================================

class EvaluationQuestionResult(BaseModel):

    question: str

    expected_relevant_chunks: int

    retrieved_chunks: int

    retrieved_chunk_ids: list[str]

    retrieved_contents: list[RetrievedEvaluationChunk]

    precision_at_k: float

    recall_at_k: float

    reciprocal_rank: float

    retrieval_latency_ms: float


# ============================================================
# 5. COMPLETE EVALUATION RESPONSE
# ============================================================

class RAGEvaluationResponse(BaseModel):

    success: bool

    evaluation_type: str

    total_questions: int

    top_k: int

    average_precision_at_k: float

    average_recall_at_k: float

    mean_reciprocal_rank: float

    average_retrieval_latency_ms: float

    results: list[EvaluationQuestionResult]


# ============================================================
# 6. DOCUMENT CHUNK INFORMATION
# ============================================================

class EvaluationChunk(BaseModel):

    chunk_id: str

    document_id: str

    filename: str

    page_number: Optional[int] = None

    content: str

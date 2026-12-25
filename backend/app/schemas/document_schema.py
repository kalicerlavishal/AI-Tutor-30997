
from pydantic import BaseModel, Field
from typing import Optional


# =====================================================
# 1. DOCUMENT UPLOAD SCHEMAS
# =====================================================

class DocumentUploadResponse(BaseModel):

    success: bool

    message: str

    document_id: str

    filename: str

    total_pages: int

    total_chunks: int


# =====================================================
# 2. DOCUMENT INFORMATION SCHEMAS
# =====================================================

class DocumentResponse(BaseModel):

    document_id: str

    filename: str

    total_pages: int

    total_chunks: int

    status: str

    created_at: Optional[str] = None


class DocumentListResponse(BaseModel):

    success: bool

    total_documents: int

    documents: list[DocumentResponse]


# =====================================================
# 3. RAG QUESTION REQUEST SCHEMA
# =====================================================

class RAGQuestionRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        description="Question to be answered using uploaded documents"
    )

    document_id: Optional[str] = Field(
        default=None,
        description="Optional document ID to restrict retrieval"
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10,
        description="Number of relevant document chunks to retrieve"
    )


# =====================================================
# 4. RETRIEVED SOURCE SCHEMA
# =====================================================

class RetrievedSource(BaseModel):

    document_id: str

    filename: str

    chunk_id: str

    page_number: Optional[int] = None

    content: str

    similarity_score: Optional[float] = None


# =====================================================
# 5. RAG QUESTION RESPONSE SCHEMA
# =====================================================

class RAGQuestionResponse(BaseModel):

    success: bool

    question: str

    answer: str

    retrieved_chunks: int

    sources: list[RetrievedSource]

    model: str

    inference_latency_ms: float

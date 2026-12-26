
from pydantic import BaseModel, Field
from typing import Optional


class UploadedFileResult(BaseModel):
    success: bool
    message: str
    document_id: Optional[str] = None
    filename: str
    file_type: Optional[str] = None
    total_pages: int = 0
    total_chunks: int = 0


class DocumentUploadResponse(BaseModel):
    success: bool
    message: str
    total_files: int
    successful_files: int
    failed_files: int
    results: list[UploadedFileResult]


class DocumentResponse(BaseModel):
    document_id: str
    filename: str
    file_type: Optional[str] = None
    total_pages: int = 0
    total_chunks: int = 0
    status: str
    created_at: Optional[str] = None


class DocumentListResponse(BaseModel):
    success: bool
    total_documents: int
    documents: list[DocumentResponse]


class RAGQuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Question to be answered using uploaded documents."
    )

    document_id: Optional[str] = Field(
        default=None,
        description="Optional document ID to restrict retrieval to one document."
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10,
        description="Number of relevant chunks to retrieve (1–10)."
    )


class RetrievedSource(BaseModel):
    document_id: str
    filename: str
    chunk_id: str
    page_number: Optional[int] = None
    sheet_name: Optional[str] = None
    row_number: Optional[int] = None
    source_location: Optional[str] = None
    content: str
    similarity_score: Optional[float] = None


class RAGQuestionResponse(BaseModel):
    success: bool
    question: str
    answer: str
    retrieved_chunks: int
    sources: list[RetrievedSource]
    model: str
    inference_latency_ms: float

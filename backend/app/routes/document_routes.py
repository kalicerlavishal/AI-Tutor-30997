
from typing import List

from fastapi import APIRouter, UploadFile, File

from app.schemas.document_schema import RAGQuestionRequest

from app.controllers.document_controller import (
    upload_documents_controller,
    get_document_controller,
    get_documents_controller,
    delete_document_controller,
    ask_document_question_controller,
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents and RAG"]
)


@router.post(
    "/upload",
    summary="Upload and process documents",
    description=(
        "Upload between 1 and 5 documents in one request. "
        "Supported formats: PDF, DOCX, TXT, CSV and XLSX. "
        "Each file is processed independently and receives its own document ID. "
        "The response contains an individual success or failure result for every file."
    )
)
async def upload_documents(
    files: List[UploadFile] = File(
        ...,
        description="Select between 1 and 5 files. Supported formats: PDF, DOCX, TXT, CSV and XLSX."
    )
):
    return await upload_documents_controller(files)


@router.get(
    "/",
    summary="Get all uploaded documents"
)
def get_all_documents():
    return get_documents_controller()


@router.get(
    "/{document_id}",
    summary="Get document details"
)
def get_document(document_id: str):
    return get_document_controller(document_id)


@router.delete(
    "/{document_id}",
    summary="Delete a document"
)
def delete_document(document_id: str):
    return delete_document_controller(document_id)


@router.post(
    "/ask",
    summary="Ask a question using RAG",
    description=(
        "Retrieves relevant chunks from the uploaded documents "
        "and generates an answer using Gemini. "
        "Optionally provide a document ID to restrict retrieval to that document."
    )
)
def ask_question(request: RAGQuestionRequest):
    return ask_document_question_controller(request)

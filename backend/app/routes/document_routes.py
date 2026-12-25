
# backend/app/routes/document_routes.py

from fastapi import APIRouter, UploadFile, File

from app.schemas.document_schema import (
    RAGQuestionRequest
)

from app.controllers.document_controller import (
    upload_document_controller,
    get_document_controller,
    get_documents_controller,
    delete_document_controller,
    ask_document_question_controller,
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents and RAG"]
)


# ============================================================
# 1. UPLOAD PDF DOCUMENT
# ============================================================

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload and process a PDF document.
    """

    return await upload_document_controller(file)


# ============================================================
# 2. GET ALL DOCUMENTS
# ============================================================

@router.get("/")
def get_all_documents():
    """
    Retrieve all uploaded documents.
    """

    return get_documents_controller()


# ============================================================
# 3. GET DOCUMENT BY ID
# ============================================================

@router.get("/{document_id}")
def get_document(document_id: str):
    """
    Retrieve document metadata using document ID.
    """

    return get_document_controller(document_id)


# ============================================================
# 4. DELETE DOCUMENT
# ============================================================

@router.delete("/{document_id}")
def delete_document(document_id: str):
    """
    Delete document metadata and its vectors.
    """

    return delete_document_controller(document_id)


# ============================================================
# 5. ASK QUESTION USING RAG
# ============================================================

@router.post("/ask")
def ask_question(request: RAGQuestionRequest):
    """
    Ask a question using retrieved document context.
    """

    return ask_document_question_controller(request)


# backend/app/controllers/document_controller.py

from fastapi import UploadFile, HTTPException

from app.services.document_service import (
    upload_document,
    get_document_details,
    get_documents,
    remove_document,
    ask_document_question,
)


# ============================================================
# 1. UPLOAD DOCUMENT
# ============================================================

async def upload_document_controller(file: UploadFile):
    """
    Handles PDF upload requests.
    """

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required."
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    try:
        file_content = await file.read()

        if not file_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        result = upload_document(
            file_content=file_content,
            filename=file.filename
        )

        return result

    except HTTPException:
        raise

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        await file.close()


# ============================================================
# 2. GET DOCUMENT DETAILS
# ============================================================

def get_document_controller(document_id: str):
    """
    Retrieves a document using its ID.
    """

    try:
        return get_document_details(document_id)

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ============================================================
# 3. GET ALL DOCUMENTS
# ============================================================

def get_documents_controller():
    """
    Retrieves all uploaded documents.
    """

    try:
        return get_documents()

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ============================================================
# 4. DELETE DOCUMENT
# ============================================================

def delete_document_controller(document_id: str):
    """
    Deletes a document and its stored vectors.
    """

    try:
        return remove_document(document_id)

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ============================================================
# 5. ASK QUESTION USING RAG
# ============================================================

def ask_document_question_controller(request):
    """
    Handles student questions about uploaded documents.
    """

    try:
        return ask_document_question(
            question=request.question,
            document_id=request.document_id,
            top_k=request.top_k
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

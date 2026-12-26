
from pathlib import Path

from fastapi import UploadFile, HTTPException

from app.services.document_service import (
    upload_document,
    get_document_details,
    get_documents,
    remove_document,
    ask_document_question,
)

from app.schemas.document_schema import (
    DocumentUploadResponse,
    UploadedFileResult,
)


MAX_FILES_PER_REQUEST = 5
MAX_FILE_SIZE_BYTES = 20 * 1024 * 1024

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".csv",
    ".xlsx",
}


async def upload_documents_controller(files: list[UploadFile]):
    """
    Validates the batch and processes each file independently.
    A failure in one file does not stop the remaining files.
    """

    if not files:
        raise HTTPException(
            status_code=400,
            detail="Please select at least one file."
        )

    if len(files) > MAX_FILES_PER_REQUEST:
        raise HTTPException(
            status_code=400,
            detail="A maximum of 5 files can be uploaded in one request."
        )

    results = []

    try:
        for file in files:
            filename = file.filename or "unnamed_file"

            try:
                if not file.filename:
                    raise ValueError("Filename is required.")

                extension = Path(filename).suffix.lower()

                if extension not in SUPPORTED_EXTENSIONS:
                    raise ValueError(
                        "Unsupported file format. Allowed formats: PDF, DOCX, TXT, CSV and XLSX."
                    )

                file_content = await file.read(
                    MAX_FILE_SIZE_BYTES + 1
                )

                if not file_content:
                    raise ValueError("Uploaded file is empty.")

                if len(file_content) > MAX_FILE_SIZE_BYTES:
                    raise ValueError(
                        "File size exceeds the 20 MB limit."
                    )

                result = upload_document(
                    file_content=file_content,
                    filename=filename
                )

                results.append(result)

            except Exception as error:
                results.append(
                    UploadedFileResult(
                        success=False,
                        message=str(error),
                        filename=filename,
                        file_type=Path(filename).suffix.lower().lstrip(".")
                    )
                )

            finally:
                await file.close()

    finally:
        # Ensure all remaining files are closed if processing is interrupted.
        for file in files:
            if not file.file.closed:
                await file.close()

    successful_files = sum(
        1 for result in results if result.success
    )

    failed_files = len(results) - successful_files

    return DocumentUploadResponse(
        success=failed_files == 0,
        message=(
            "All files processed successfully."
            if failed_files == 0
            else "Upload batch completed. Check individual file results."
        ),
        total_files=len(results),
        successful_files=successful_files,
        failed_files=failed_files,
        results=results
    )


def get_document_controller(document_id: str):
    try:
        return get_document_details(document_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


def get_documents_controller():
    try:
        return get_documents()
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


def delete_document_controller(document_id: str):
    try:
        return remove_document(document_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


def ask_document_question_controller(request):
    try:
        return ask_document_question(
            question=request.question,
            document_id=request.document_id,
            top_k=request.top_k
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

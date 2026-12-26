from fastapi import HTTPException

from app.services.evaluation_service import (
    run_rag_evaluation,
    get_document_chunks_for_evaluation
)

from app.schemas.evaluation_schema import (
    RAGEvaluationRequest
)


# ============================================================
# 1. RUN EVALUATION
# ============================================================

def run_rag_evaluation_controller(
    request: RAGEvaluationRequest
):
    try:
        return run_rag_evaluation(request)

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


# ============================================================
# 2. GET DOCUMENT CHUNKS
# ============================================================

def get_evaluation_chunks_controller(
    document_id: str
):
    try:
        return get_document_chunks_for_evaluation(
            document_id
        )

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
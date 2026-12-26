
import time

from app.integrations.embedding_integration import (
    generate_query_embedding
)

from app.integrations.chroma_integration import (
    search_similar_chunks,
    get_document_collection
)

from app.schemas.evaluation_schema import (
    EvaluationQuestionResult,
    RAGEvaluationRequest,
    RAGEvaluationResponse,
    EvaluationChunk,
    RetrievedEvaluationChunk
)

from app.repositories.document_repository import (
    get_document_by_id
)


# ============================================================
# 1. PRECISION@K
# ============================================================

def calculate_precision_at_k(
    retrieved_ids: list[str],
    relevant_ids: set[str],
    top_k: int
) -> float:

    relevant_retrieved = sum(
        1 for chunk_id in retrieved_ids[:top_k]
        if chunk_id in relevant_ids
    )

    return round(
        relevant_retrieved / top_k,
        4
    )


# ============================================================
# 2. RECALL@K
# ============================================================

def calculate_recall_at_k(
    retrieved_ids: list[str],
    relevant_ids: set[str],
    top_k: int
) -> float:

    if not relevant_ids:
        return 0.0

    relevant_retrieved = sum(
        1 for chunk_id in retrieved_ids[:top_k]
        if chunk_id in relevant_ids
    )

    return round(
        relevant_retrieved / len(relevant_ids),
        4
    )


# ============================================================
# 3. MEAN RECIPROCAL RANK
# ============================================================

def calculate_reciprocal_rank(
    retrieved_ids: list[str],
    relevant_ids: set[str]
) -> float:

    for rank, chunk_id in enumerate(
        retrieved_ids,
        start=1
    ):

        if chunk_id in relevant_ids:
            return round(1 / rank, 4)

    return 0.0


# ============================================================
# 4. GET DOCUMENT CHUNKS FOR EVALUATION
# ============================================================

def get_document_chunks_for_evaluation(
    document_id: str
):

    document = get_document_by_id(document_id)

    if not document:
        raise ValueError(
            "Document not found."
        )

    if document.get("status") != "completed":
        raise ValueError(
            "Document is not ready for evaluation."
        )

    collection = get_document_collection()

    try:

        stored = collection.get(
            where={
                "document_id": document_id
            },
            include=[
                "documents",
                "metadatas"
            ]
        )

        ids = stored.get("ids", [])

        contents = (
            stored.get("documents", []) or []
        )

        metadatas = (
            stored.get("metadatas", []) or []
        )

        chunks = []

        for chunk_id, content, metadata in zip(
            ids,
            contents,
            metadatas
        ):

            chunks.append(
                EvaluationChunk(
                    chunk_id=chunk_id,
                    document_id=metadata.get(
                        "document_id",
                        document_id
                    ),
                    filename=metadata.get(
                        "filename",
                        document.get("filename", "")
                    ),
                    page_number=metadata.get(
                        "page_number"
                    ),
                    content=content or ""
                )
            )

        return {
            "success": True,
            "document_id": document_id,
            "total_chunks": len(chunks),
            "chunks": chunks
        }

    except Exception as e:

        raise RuntimeError(
            f"Unable to retrieve document chunks: {str(e)}"
        )


# ============================================================
# 5. RUN RAG RETRIEVAL EVALUATION
# ============================================================

def run_rag_evaluation(
    request: RAGEvaluationRequest
):
    """
    Evaluates RAG retrieval quality using:

    1. Precision@K
    2. Recall@K
    3. Mean Reciprocal Rank
    4. Retrieval Latency

    Also returns retrieved chunk content and similarity scores
    for retrieval debugging.
    """

    # --------------------------------------------------------
    # STEP 1: Validate document
    # --------------------------------------------------------

    if request.document_id:

        document = get_document_by_id(
            request.document_id
        )

        if not document:
            raise ValueError(
                "Document not found."
            )

        if document.get("status") != "completed":
            raise ValueError(
                "The selected document is not ready for evaluation."
            )

    question_results = []

    # --------------------------------------------------------
    # STEP 2: Evaluate each question
    # --------------------------------------------------------

    for evaluation_question in request.questions:

        question = evaluation_question.question.strip()

        if not question:
            raise ValueError(
                "Evaluation question cannot be empty."
            )

        relevant_ids = set(
            evaluation_question.relevant_chunk_ids
        )

        if len(relevant_ids) != len(
            evaluation_question.relevant_chunk_ids
        ):
            raise ValueError(
                f"Duplicate relevant chunk IDs found for question: {question}"
            )

        # ----------------------------------------------------
        # STEP 3: Generate query embedding
        # ----------------------------------------------------

        query_embedding = generate_query_embedding(
            question
        )

        # ----------------------------------------------------
        # STEP 4: Retrieve chunks and measure latency
        # ----------------------------------------------------

        retrieval_start = time.perf_counter()

        retrieved_chunks = search_similar_chunks(
            query_embedding=query_embedding,
            top_k=request.top_k,
            document_id=request.document_id
        )

        retrieval_latency = round(
            (time.perf_counter() - retrieval_start) * 1000,
            2
        )

        # ----------------------------------------------------
        # STEP 5: Extract retrieved chunk IDs
        # ----------------------------------------------------

        retrieved_ids = [
            chunk["chunk_id"]
            for chunk in retrieved_chunks
        ]

        # ----------------------------------------------------
        # STEP 6: Calculate evaluation metrics
        # ----------------------------------------------------

        precision = calculate_precision_at_k(
            retrieved_ids,
            relevant_ids,
            request.top_k
        )

        recall = calculate_recall_at_k(
            retrieved_ids,
            relevant_ids,
            request.top_k
        )

        reciprocal_rank = calculate_reciprocal_rank(
            retrieved_ids,
            relevant_ids
        )

        # ----------------------------------------------------
        # STEP 7: Prepare retrieved chunk details
        # ----------------------------------------------------

        retrieved_contents = []

        for chunk in retrieved_chunks:

            chunk_id = chunk["chunk_id"]

            retrieved_contents.append(
                RetrievedEvaluationChunk(
                    chunk_id=chunk_id,

                    document_id=chunk["document_id"],

                    filename=chunk["filename"],

                    page_number=chunk.get(
                        "page_number"
                    ),

                    content=chunk.get(
                        "content",
                        ""
                    ),

                    similarity_score=chunk.get(
                        "similarity_score"
                    ),

                    is_relevant=(
                        chunk_id in relevant_ids
                    )
                )
            )

        # ----------------------------------------------------
        # STEP 8: Store individual question result
        # ----------------------------------------------------

        question_results.append(
            EvaluationQuestionResult(
                question=question,

                expected_relevant_chunks=len(
                    relevant_ids
                ),

                retrieved_chunks=len(
                    retrieved_chunks
                ),

                retrieved_chunk_ids=retrieved_ids,

                retrieved_contents=retrieved_contents,

                precision_at_k=precision,

                recall_at_k=recall,

                reciprocal_rank=reciprocal_rank,

                retrieval_latency_ms=retrieval_latency
            )
        )

    # ========================================================
    # 9. CALCULATE AVERAGE METRICS
    # ========================================================

    def average(values):

        if not values:
            return 0.0

        return round(
            sum(values) / len(values),
            4
        )

    return RAGEvaluationResponse(
        success=True,

        evaluation_type="Retrieval Evaluation",

        total_questions=len(question_results),

        top_k=request.top_k,

        average_precision_at_k=average([
            result.precision_at_k
            for result in question_results
        ]),

        average_recall_at_k=average([
            result.recall_at_k
            for result in question_results
        ]),

        mean_reciprocal_rank=average([
            result.reciprocal_rank
            for result in question_results
        ]),

        average_retrieval_latency_ms=average([
            result.retrieval_latency_ms
            for result in question_results
        ]),

        results=question_results
    )

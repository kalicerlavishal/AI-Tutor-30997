
import chromadb

from chromadb.config import Settings


# ============================================================
# 1. CHROMADB CONFIGURATION
# ============================================================

CHROMA_DB_PATH = "./chroma_db"

COLLECTION_NAME = "ai_tutor_documents"

chroma_client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH,
    settings=Settings(
        anonymized_telemetry=False
    )
)


# ============================================================
# 2. GET OR CREATE DOCUMENT COLLECTION
# ============================================================

def get_document_collection():
    """
    Creates the document collection if it does not exist.
    Otherwise, returns the existing collection.

    Uses cosine distance for similarity search.
    """

    try:
        collection = chroma_client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={
                "description": "AI Tutor document embeddings",
                "hnsw:space": "cosine"
            }
        )

        return collection

    except Exception as error:
        raise RuntimeError(
            f"Unable to access ChromaDB collection: {error}"
        )


# ============================================================
# 3. STORE DOCUMENT CHUNKS AND EMBEDDINGS
# ============================================================

def add_document_chunks(
    document_id: str,
    filename: str,
    chunks: list[str],
    embeddings: list[list[float]],
    chunk_metadata: list[dict]
):
    """
    Stores document chunks, embeddings and source metadata.

    Supported source metadata:
        - page_number
        - sheet_name
        - row_number
        - source_location
        - file_type

    Optional metadata fields are omitted when unavailable.
    """

    if not chunks:
        raise ValueError(
            "Document chunks cannot be empty."
        )

    if not (
        len(chunks) == len(embeddings) == len(chunk_metadata)
    ):
        raise ValueError(
            "Chunks, embeddings and metadata must have equal lengths."
        )

    try:
        collection = get_document_collection()

        ids = [
            f"{document_id}_{index}"
            for index in range(len(chunks))
        ]

        metadatas = []

        for index, source_metadata in enumerate(chunk_metadata):

            metadata = {
                "document_id": document_id,
                "filename": filename,
                "chunk_id": ids[index]
            }

            optional_fields = [
                "page_number",
                "sheet_name",
                "row_number",
                "source_location",
                "file_type"
            ]

            for field in optional_fields:

                value = source_metadata.get(field)

                if value is not None:
                    metadata[field] = value

            metadatas.append(metadata)

        collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return {
            "success": True,
            "document_id": document_id,
            "total_chunks": len(chunks)
        }

    except Exception as error:
        raise RuntimeError(
            f"Unable to store document chunks: {error}"
        )


# ============================================================
# 4. SEARCH SIMILAR DOCUMENT CHUNKS
# ============================================================

def search_similar_chunks(
    query_embedding: list[float],
    top_k: int = 3,
    document_id: str = None
):
    """
    Retrieves the most relevant document chunks.

    Workflow:
        1. Check whether the collection contains chunks.
        2. Apply an optional document ID filter.
        3. Perform cosine similarity search.
        4. Return content and source metadata.

    Args:
        query_embedding: Normalized embedding of the question.
        top_k: Number of relevant chunks to retrieve.
        document_id: Optional document ID filter.
    """

    try:
        collection = get_document_collection()

        # ----------------------------------------------------
        # STEP 1: Check collection availability
        # ----------------------------------------------------

        total_chunks = collection.count()

        if total_chunks == 0:
            return []

        # ----------------------------------------------------
        # STEP 2: Prepare document filter
        # ----------------------------------------------------

        where_filter = None

        if document_id:
            where_filter = {
                "document_id": document_id
            }

        # ----------------------------------------------------
        # STEP 3: Perform similarity search
        # ----------------------------------------------------

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, total_chunks),
            where=where_filter,
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        # ----------------------------------------------------
        # STEP 4: Extract retrieved results
        # ----------------------------------------------------

        retrieved_chunks = []

        documents = results.get(
            "documents", [[]]
        )[0] or []

        metadatas = results.get(
            "metadatas", [[]]
        )[0] or []

        distances = results.get(
            "distances", [[]]
        )[0] or []

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):

            retrieved_chunks.append({
                "document_id": metadata.get("document_id"),
                "filename": metadata.get("filename"),
                "chunk_id": metadata.get("chunk_id"),

                "page_number": metadata.get("page_number"),
                "sheet_name": metadata.get("sheet_name"),
                "row_number": metadata.get("row_number"),
                "source_location": metadata.get("source_location"),

                "file_type": metadata.get("file_type"),

                "content": document,

                "similarity_score": round(
                    1 - distance,
                    4
                )
            })

        return retrieved_chunks

    except Exception as error:
        raise RuntimeError(
            f"Document similarity search failed: {error}"
        )


# ============================================================
# 5. DELETE DOCUMENT VECTORS
# ============================================================

def delete_document_vectors(document_id: str):
    """
    Deletes all chunks associated with a document ID.
    """

    try:
        collection = get_document_collection()

        collection.delete(
            where={
                "document_id": document_id
            }
        )

        return {
            "success": True,
            "document_id": document_id,
            "message": "Document vectors deleted successfully."
        }

    except Exception as error:
        raise RuntimeError(
            f"Unable to delete document vectors: {error}"
        )


# ============================================================
# 6. GET COLLECTION INFORMATION
# ============================================================

def get_collection_info():
    """
    Returns basic information about the ChromaDB collection.
    """

    try:
        collection = get_document_collection()

        return {
            "collection_name": COLLECTION_NAME,
            "total_chunks": collection.count(),
            "storage_path": CHROMA_DB_PATH
        }

    except Exception as error:
        raise RuntimeError(
            f"Unable to retrieve collection information: {error}"
        )
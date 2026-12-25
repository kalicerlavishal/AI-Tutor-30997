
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

    except Exception as e:

        raise RuntimeError(
            f"Unable to access ChromaDB collection: {str(e)}"
        )


# ============================================================
# 3. STORE DOCUMENT CHUNKS AND EMBEDDINGS
# ============================================================

def add_document_chunks(
    document_id: str,
    filename: str,
    chunks: list[str],
    embeddings: list[list[float]],
    page_numbers: list[int]
):
    """
    Stores document chunks, embeddings and metadata in ChromaDB.
    """

    if not chunks:
        raise ValueError("Document chunks cannot be empty.")

    if not (
        len(chunks) == len(embeddings) == len(page_numbers)
    ):
        raise ValueError(
            "Chunks, embeddings and page numbers must have equal lengths."
        )

    try:

        collection = get_document_collection()

        ids = [
            f"{document_id}_{index}"
            for index in range(len(chunks))
        ]

        metadatas = [
            {
                "document_id": document_id,
                "filename": filename,
                "chunk_id": ids[index],
                "page_number": int(page_numbers[index])
            }
            for index in range(len(chunks))
        ]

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

    except Exception as e:

        raise RuntimeError(
            f"Unable to store document chunks: {str(e)}"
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

    Uses cosine distance to identify semantically
    similar document chunks.
    """

    try:

        collection = get_document_collection()

        where_filter = None

        if document_id:
            where_filter = {
                "document_id": document_id
            }

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=where_filter,
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        retrieved_chunks = []

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):

            retrieved_chunks.append({
                "document_id": metadata["document_id"],
                "filename": metadata["filename"],
                "chunk_id": metadata["chunk_id"],
                "page_number": metadata["page_number"],
                "content": document,
                "similarity_score": round(
                    1 - distance, 4
                )
            })

        return retrieved_chunks

    except Exception as e:

        raise RuntimeError(
            f"Document similarity search failed: {str(e)}"
        )


# ============================================================
# 5. DELETE DOCUMENT VECTORS
# ============================================================

def delete_document_vectors(document_id: str):
    """
    Deletes all chunks associated with a document.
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

    except Exception as e:

        raise RuntimeError(
            f"Unable to delete document vectors: {str(e)}"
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

    except Exception as e:

        raise RuntimeError(
            f"Unable to retrieve collection information: {str(e)}"
        )

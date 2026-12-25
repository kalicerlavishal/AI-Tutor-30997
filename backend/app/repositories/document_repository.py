
from datetime import datetime, timezone

from bson import ObjectId

from app.core.database import get_database


# ============================================================
# 1. MONGODB DOCUMENT COLLECTION
# ============================================================

database = get_database()

documents_collection = database["documents"]


# ============================================================
# 2. CREATE DOCUMENT METADATA
# ============================================================

def create_document(document_data: dict):
    """
    Stores document metadata in MongoDB.
    """

    try:
        now = datetime.now(timezone.utc)

        document_data["created_at"] = now
        document_data["updated_at"] = now

        result = documents_collection.insert_one(document_data)

        return str(result.inserted_id)

    except Exception as e:
        raise RuntimeError(
            f"Unable to create document metadata: {str(e)}"
        )


# ============================================================
# 3. GET DOCUMENT BY ID
# ============================================================

def get_document_by_id(document_id: str):
    """
    Retrieves document metadata using its MongoDB ID.
    """

    try:
        if not ObjectId.is_valid(document_id):
            return None

        document = documents_collection.find_one(
            {"_id": ObjectId(document_id)}
        )

        if document:
            document["document_id"] = str(document.pop("_id"))

        return document

    except Exception as e:
        raise RuntimeError(
            f"Unable to retrieve document: {str(e)}"
        )


# ============================================================
# 4. GET ALL DOCUMENTS
# ============================================================

def get_all_documents():
    """
    Retrieves all uploaded document metadata.
    """

    try:
        documents = documents_collection.find().sort(
            "created_at", -1
        )

        result = []

        for document in documents:
            document["document_id"] = str(document.pop("_id"))
            result.append(document)

        return result

    except Exception as e:
        raise RuntimeError(
            f"Unable to retrieve documents: {str(e)}"
        )


# ============================================================
# 5. UPDATE DOCUMENT STATUS
# ============================================================

def update_document_status(
    document_id: str,
    status: str,
    total_chunks: int = None,
    total_pages: int = None,
    error_message: str = None
):
    """
    Updates document processing status and related metadata.
    """

    try:
        if not ObjectId.is_valid(document_id):
            return False

        update_data = {
            "status": status,
            "updated_at": datetime.now(timezone.utc)
        }

        if total_chunks is not None:
            update_data["total_chunks"] = total_chunks

        if total_pages is not None:
            update_data["total_pages"] = total_pages

        if error_message is not None:
            update_data["error_message"] = error_message

        result = documents_collection.update_one(
            {"_id": ObjectId(document_id)},
            {"$set": update_data}
        )

        return result.matched_count > 0

    except Exception as e:
        raise RuntimeError(
            f"Unable to update document status: {str(e)}"
        )


# ============================================================
# 6. DELETE DOCUMENT METADATA
# ============================================================

def delete_document(document_id: str):
    """
    Deletes document metadata from MongoDB.
    """

    try:
        if not ObjectId.is_valid(document_id):
            return False

        result = documents_collection.delete_one(
            {"_id": ObjectId(document_id)}
        )

        return result.deleted_count > 0

    except Exception as e:
        raise RuntimeError(
            f"Unable to delete document metadata: {str(e)}"
        )


# ============================================================
# 7. CHECK DOCUMENT EXISTENCE
# ============================================================

def document_exists(document_id: str) -> bool:
    """
    Checks whether a document exists in MongoDB.
    """

    try:
        if not ObjectId.is_valid(document_id):
            return False

        return documents_collection.find_one(
            {"_id": ObjectId(document_id)},
            {"_id": 1}
        ) is not None

    except Exception as e:
        raise RuntimeError(
            f"Unable to check document existence: {str(e)}"
        )

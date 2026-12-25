from datetime import datetime, timezone


def create_conversation_document(user_id: str, title: str):
    current_time = datetime.now(timezone.utc)

    return {
        "user_id": user_id,
        "title": title,
        "created_at": current_time,
        "updated_at": current_time
    }
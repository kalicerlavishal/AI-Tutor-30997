from datetime import datetime, timezone


def create_message_document(
    conversation_id: str,
    user_id: str,
    role: str,
    content: str
):
    return {
        "conversation_id": conversation_id,
        "user_id": user_id,
        "role": role,
        "content": content,
        "created_at": datetime.now(timezone.utc)
    }
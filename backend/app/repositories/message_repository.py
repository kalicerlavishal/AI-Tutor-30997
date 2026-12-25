from app.core.database import database

messages_collection = database["messages"]


def create_message(message_data: dict):
    result = messages_collection.insert_one(message_data)
    return str(result.inserted_id)


def get_conversation_messages(conversation_id: str):
    return list(
        messages_collection.find(
            {"conversation_id": conversation_id}
        ).sort("created_at", 1)
    )
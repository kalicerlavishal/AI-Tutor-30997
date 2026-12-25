from app.core.database import database

conversations_collection = database["conversations"]

def create_conversation(conversation_data: dict):
    result = conversations_collection.insert_one(conversation_data)
    return str(result.inserted_id)


def find_conversation_by_id(conversation_id: str):
    from bson import ObjectId
    from bson.errors import InvalidId

    try:
        object_id = ObjectId(conversation_id)
    except InvalidId:
        return None

    return conversations_collection.find_one({"_id": object_id})


def update_conversation(conversation_id: str, update_data: dict):
    from bson import ObjectId

    conversations_collection.update_one(
        {"_id": ObjectId(conversation_id)},
        {"$set": update_data}
    )
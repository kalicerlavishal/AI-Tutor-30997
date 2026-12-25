from app.core.database import users_collection


def find_user_by_email(email: str):
    return users_collection.find_one({"email": email})


def find_user_by_username(username: str):
    return users_collection.find_one({"username": username})


def create_user(user_data: dict):
    result = users_collection.insert_one(user_data)
    return result.inserted_id


def find_user_by_id(user_id: str):
    from bson import ObjectId
    from bson.errors import InvalidId

    try:
        object_id = ObjectId(user_id)
    except InvalidId:
        return None

    return users_collection.find_one({"_id": object_id})
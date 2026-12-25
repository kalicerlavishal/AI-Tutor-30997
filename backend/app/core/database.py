from pymongo import MongoClient
from app.core.config import settings

# Create MongoDB client
client = MongoClient(settings.MONGODB_URL)

# Select database
database = client[settings.DATABASE_NAME]

# Users collection
users_collection = database["users"]


def get_database():
    return database
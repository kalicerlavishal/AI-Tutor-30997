
from app.repositories import usage_repository


# 1. Get usage records for a learner
def get_user_usage(user_id: str):

    records = usage_repository.get_usage_by_user(user_id)

    return records


# 2. Get usage records for a conversation
def get_conversation_usage(conversation_id: str):

    records = usage_repository.get_usage_by_conversation(
        conversation_id
    )

    return records


# 3. Get overall platform usage summary
def get_platform_usage_summary():

    summary = usage_repository.get_total_usage_summary()

    return summary

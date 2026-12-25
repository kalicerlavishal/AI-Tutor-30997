
from app.core.database import database


usage_collection = database["usage_records"]


# 1. Insert a usage record
def create_usage_record(usage_document):
    result = usage_collection.insert_one(usage_document)
    return str(result.inserted_id)


# 2. Get usage records for a particular learner
def get_usage_by_user(user_id: str):
    return list(
        usage_collection.find(
            {"user_id": user_id},
            {"_id": 0}
        ).sort("created_at", -1)
    )


# 3. Get usage records for a particular conversation
def get_usage_by_conversation(conversation_id: str):
    return list(
        usage_collection.find(
            {"conversation_id": conversation_id},
            {"_id": 0}
        ).sort("created_at", -1)
    )


# 4. Get overall platform usage summary
def get_total_usage_summary():

    pipeline = [
        {
            "$group": {
                "_id": None,
                "total_requests": {"$sum": 1},
                "total_input_tokens": {"$sum": "$input_tokens"},
                "total_output_tokens": {"$sum": "$output_tokens"},
                "total_thoughts_tokens": {"$sum": "$thoughts_tokens"},
                "total_tokens": {"$sum": "$total_tokens"},
                "total_input_cost_usd": {"$sum": "$input_cost_usd"},
                "total_output_cost_usd": {"$sum": "$output_cost_usd"},
                "total_cost_usd": {"$sum": "$total_cost_usd"}
            }
        }
    ]

    result = list(usage_collection.aggregate(pipeline))

    if not result:
        return {
            "total_requests": 0,
            "total_input_tokens": 0,
            "total_output_tokens": 0,
            "total_thoughts_tokens": 0,
            "total_tokens": 0,
            "total_input_cost_usd": 0.0,
            "total_output_cost_usd": 0.0,
            "total_cost_usd": 0.0
        }

    summary = result[0]
    summary.pop("_id", None)

    # Round aggregated costs
    summary["total_input_cost_usd"] = round(
        summary["total_input_cost_usd"], 8
    )

    summary["total_output_cost_usd"] = round(
        summary["total_output_cost_usd"], 8
    )

    summary["total_cost_usd"] = round(
        summary["total_cost_usd"], 8
    )

    return summary

from datetime import datetime, timezone


def create_usage_document(
    user_id: str,
    conversation_id: str,
    model: str,
    input_tokens: int,
    output_tokens: int,
    thoughts_tokens: int,
    tool_use_prompt_tokens: int,
    total_tokens: int,
    input_cost_usd: float,
    output_cost_usd: float,
    total_cost_usd: float
):
    return {
        "user_id": user_id,
        "conversation_id": conversation_id,
        "model": model,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "thoughts_tokens": thoughts_tokens,
        "tool_use_prompt_tokens": tool_use_prompt_tokens,
        "total_tokens": total_tokens,
        "input_cost_usd": input_cost_usd,
        "output_cost_usd": output_cost_usd,
        "total_cost_usd": total_cost_usd,
        "created_at": datetime.now(timezone.utc)
    }
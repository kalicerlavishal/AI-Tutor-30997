
from app.integrations.gemini_client import client, GEMINI_MODEL


def generate_response(prompt: str):

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    usage = response.usage_metadata

    input_tokens = (
        usage.prompt_token_count if usage else 0
    )

    output_tokens = (
        usage.candidates_token_count if usage else 0
    )

    thoughts_tokens = (
        getattr(usage, "thoughts_token_count", 0) or 0
        if usage else 0
    )

    tool_use_prompt_tokens = (
        getattr(usage, "tool_use_prompt_token_count", 0) or 0
        if usage else 0
    )

    total_tokens = (
        usage.total_token_count if usage else 0
    )

    return {
        "answer": response.text,
        "model": GEMINI_MODEL,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "thoughts_tokens": thoughts_tokens,
        "tool_use_prompt_tokens": tool_use_prompt_tokens,
        "total_tokens": total_tokens
    }

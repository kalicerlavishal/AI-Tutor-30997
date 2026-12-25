
from datetime import datetime, timezone

from app.core.config import settings

from app.repositories import (
    user_repository,
    conversation_repository,
    message_repository,
    usage_repository
)

from app.models.conversation_model import create_conversation_document
from app.models.message_model import create_message_document
from app.models.usage_model import create_usage_document

from app.services.llm_service import generate_response


def process_chat(chat_data):

    # 1. Verify user
    user = user_repository.find_user_by_id(chat_data.user_id)

    if not user:
        raise ValueError("User not found")

    if not user.get("is_active", False):
        raise ValueError("User account is inactive")

    # 2. Create or retrieve conversation
    if chat_data.conversation_id:

        conversation = conversation_repository.find_conversation_by_id(
            chat_data.conversation_id
        )

        if not conversation:
            raise ValueError("Conversation not found")

        if conversation["user_id"] != chat_data.user_id:
            raise ValueError("Conversation does not belong to this user")

        conversation_id = chat_data.conversation_id

    else:
        conversation_document = create_conversation_document(
            user_id=chat_data.user_id,
            title=chat_data.question[:50]
        )

        conversation_id = conversation_repository.create_conversation(
            conversation_document
        )

    # 3. Retrieve previous messages
    previous_messages = message_repository.get_conversation_messages(
        conversation_id
    )

    history = ""

    for message in previous_messages[-10:]:
        history += f'{message["role"]}: {message["content"]}\n'

    # 4. Prepare Gemini prompt
    prompt = f"""
You are an AI Tutor. Explain concepts clearly using simple examples.

Previous conversation:
{history}

Learner's question:
{chat_data.question}
"""

    # 5. Generate Gemini response
    gemini_result = generate_response(prompt)
    answer = gemini_result["answer"]

    if not answer:
        raise ValueError("Gemini returned an empty response")

    # 6. Calculate token usage and estimated API cost
    input_tokens = gemini_result["input_tokens"]
    output_tokens = gemini_result["output_tokens"]
    thoughts_tokens = gemini_result["thoughts_tokens"]
    tool_use_prompt_tokens = gemini_result["tool_use_prompt_tokens"]

    # Include thinking tokens in billable output tokens
    billable_output_tokens = output_tokens + thoughts_tokens

    input_cost = (
        input_tokens * settings.GEMINI_INPUT_PRICE_PER_MILLION
    ) / 1_000_000

    output_cost = (
        billable_output_tokens * settings.GEMINI_OUTPUT_PRICE_PER_MILLION
    ) / 1_000_000

    usage = {
        "model": gemini_result["model"],
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "thoughts_tokens": thoughts_tokens,
        "tool_use_prompt_tokens": tool_use_prompt_tokens,
        "total_tokens": gemini_result["total_tokens"],
        "input_cost_usd": round(input_cost, 8),
        "output_cost_usd": round(output_cost, 8),
        "total_cost_usd": round(input_cost + output_cost, 8)
    }

    # 7. Save usage record in MongoDB
    usage_document = create_usage_document(
        user_id=chat_data.user_id,
        conversation_id=conversation_id,
        model=usage["model"],
        input_tokens=usage["input_tokens"],
        output_tokens=usage["output_tokens"],
        thoughts_tokens=usage["thoughts_tokens"],
        tool_use_prompt_tokens=usage["tool_use_prompt_tokens"],
        total_tokens=usage["total_tokens"],
        input_cost_usd=usage["input_cost_usd"],
        output_cost_usd=usage["output_cost_usd"],
        total_cost_usd=usage["total_cost_usd"]
    )

    usage_repository.create_usage_record(usage_document)

    # 8. Save user message
    user_message = create_message_document(
        conversation_id=conversation_id,
        user_id=chat_data.user_id,
        role="user",
        content=chat_data.question
    )

    message_repository.create_message(user_message)

    # 9. Save assistant response
    assistant_message = create_message_document(
        conversation_id=conversation_id,
        user_id=chat_data.user_id,
        role="assistant",
        content=answer
    )

    message_repository.create_message(assistant_message)

    # 10. Update conversation timestamp
    conversation_repository.update_conversation(
        conversation_id,
        {"updated_at": datetime.now(timezone.utc)}
    )

    # 11. Return response
    return {
        "success": True,
        "conversation_id": conversation_id,
        "question": chat_data.question,
        "answer": answer,
        "usage": usage
    }

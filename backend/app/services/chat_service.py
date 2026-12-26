
import logging
from datetime import datetime, timezone

from app.core.config import settings

from app.repositories import (
    user_repository,
    conversation_repository,
    message_repository,
    usage_repository,
)

from app.models.conversation_model import create_conversation_document
from app.models.message_model import create_message_document
from app.models.usage_model import create_usage_document

from app.services.llm_service import generate_response

logger = logging.getLogger(__name__)

# Number of previous messages included in the Gemini prompt.
MAX_HISTORY_MESSAGES = 10

SYSTEM_INSTRUCTION = """
You are an AI Tutor.

Your responsibilities:
1. Explain technical and academic concepts clearly.
2. Use simple language appropriate for students.
3. Provide examples when they help understanding.
4. Break complex topics into logical steps.
5. Use code examples when the question is programming-related.
6. Do not invent facts, results, or references.
7. If a question is unclear, ask the learner for clarification.
8. Maintain the context of the ongoing conversation.
"""


def _build_prompt(previous_messages: list, current_question: str) -> str:
    """
    Construct a structured prompt using system instructions,
    previous conversation history, and the current question.
    """
    history_lines = []

    for message in previous_messages[-MAX_HISTORY_MESSAGES:]:
        role = message.get("role", "unknown")
        content = message.get("content", "")

        if role not in {"user", "assistant"} or not content:
            continue

        role_label = "Student" if role == "user" else "AI Tutor"
        history_lines.append(f"{role_label}: {content}")

    history = (
        "\n".join(history_lines)
        if history_lines
        else "No previous conversation."
    )

    return f"""
{SYSTEM_INSTRUCTION.strip()}

<conversation_history>
{history}
</conversation_history>

<current_question>
{current_question.strip()}
</current_question>

Answer the current question using the conversation history only
when it is relevant. Do not repeat the conversation history.
"""


def _calculate_usage(gemini_result: dict) -> dict:
    """Calculate token usage and estimated Gemini API cost."""
    input_tokens = gemini_result.get("input_tokens", 0)
    output_tokens = gemini_result.get("output_tokens", 0)
    thoughts_tokens = gemini_result.get("thoughts_tokens", 0)
    tool_use_prompt_tokens = gemini_result.get(
        "tool_use_prompt_tokens", 0
    )
    total_tokens = gemini_result.get("total_tokens", 0)

    # Retain the existing cost calculation approach:
    # thinking tokens are included in billable output tokens.
    billable_output_tokens = output_tokens + thoughts_tokens

    input_cost = (
        input_tokens * settings.GEMINI_INPUT_PRICE_PER_MILLION
    ) / 1_000_000

    output_cost = (
        billable_output_tokens * settings.GEMINI_OUTPUT_PRICE_PER_MILLION
    ) / 1_000_000

    return {
        "model": gemini_result["model"],
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "thoughts_tokens": thoughts_tokens,
        "tool_use_prompt_tokens": tool_use_prompt_tokens,
        "total_tokens": total_tokens,
        "input_cost_usd": round(input_cost, 8),
        "output_cost_usd": round(output_cost, 8),
        "total_cost_usd": round(input_cost + output_cost, 8),
    }


def process_chat(chat_data):
    """
    Process an AI Tutor chat request.

    Workflow:
    1. Validate the user.
    2. Create or retrieve the conversation.
    3. Retrieve previous messages.
    4. Construct the Gemini prompt.
    5. Generate the response.
    6. Calculate usage and estimated cost.
    7. Persist messages and usage information.
    8. Update conversation timestamp.
    """

    # 1. Verify user
    user = user_repository.find_user_by_id(chat_data.user_id)

    if not user:
        raise ValueError("User not found")

    if not user.get("is_active", False):
        raise ValueError("User account is inactive")

    question = chat_data.question.strip()

    if not question:
        raise ValueError("Question cannot be empty")

    # 2. Create or retrieve conversation
    if chat_data.conversation_id:
        conversation = conversation_repository.find_conversation_by_id(
            chat_data.conversation_id
        )

        if not conversation:
            raise ValueError("Conversation not found")

        if conversation.get("user_id") != chat_data.user_id:
            raise ValueError(
                "Conversation does not belong to this user"
            )

        conversation_id = chat_data.conversation_id

    else:
        conversation_document = create_conversation_document(
            user_id=chat_data.user_id,
            title=question[:50],
        )

        conversation_id = conversation_repository.create_conversation(
            conversation_document
        )

    # 3. Retrieve previous conversation messages.
    # The current question is not saved yet, so it cannot be duplicated
    # in the conversation history.
    previous_messages = message_repository.get_conversation_messages(
        conversation_id
    )

    # 4. Construct structured prompt
    prompt = _build_prompt(
        previous_messages=previous_messages,
        current_question=question,
    )

    # 5. Generate Gemini response
    logger.info(
        "Processing chat request. User=%s Conversation=%s",
        chat_data.user_id,
        conversation_id,
    )

    gemini_result = generate_response(prompt)
    answer = gemini_result.get("answer")

    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("Gemini returned an empty response")

    answer = answer.strip()

    # 6. Calculate token usage and estimated cost
    usage = _calculate_usage(gemini_result)

    # 7. Persist user message, assistant response and usage record.
    # These are separate MongoDB writes. They are not an atomic
    # transaction unless MongoDB transactions are configured.
    try:
        user_message = create_message_document(
            conversation_id=conversation_id,
            user_id=chat_data.user_id,
            role="user",
            content=question,
        )

        message_repository.create_message(user_message)

        assistant_message = create_message_document(
            conversation_id=conversation_id,
            user_id=chat_data.user_id,
            role="assistant",
            content=answer,
        )

        message_repository.create_message(assistant_message)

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
            total_cost_usd=usage["total_cost_usd"],
        )

        usage_repository.create_usage_record(usage_document)

        # 8. Update conversation timestamp
        conversation_repository.update_conversation(
            conversation_id,
            {"updated_at": datetime.now(timezone.utc)},
        )

    except Exception as error:
        logger.exception(
            "Chat response generated but persistence failed. "
            "User=%s Conversation=%s",
            chat_data.user_id,
            conversation_id,
        )

        raise RuntimeError(
            "The response was generated, but saving the conversation "
            "failed. Please check the conversation before retrying."
        ) from error

    logger.info(
        "Chat request completed successfully. "
        "User=%s Conversation=%s TotalTokens=%s",
        chat_data.user_id,
        conversation_id,
        usage["total_tokens"],
    )

    # 9. Return response
    return {
        "success": True,
        "conversation_id": conversation_id,
        "question": question,
        "answer": answer,
        "usage": usage,
    }


from fastapi import APIRouter, HTTPException

from app.controllers.usage_controller import (
    user_usage_controller,
    conversation_usage_controller,
    platform_usage_controller
)

from app.schemas.usage_schema import (
    UsageRecordResponse,
    UsageSummaryResponse
)


router = APIRouter(
    prefix="/usage",
    tags=["Usage Analytics"]
)


@router.get(
    "/user/{user_id}",
    response_model=list[UsageRecordResponse],
    summary="Get learner usage",
    description="Retrieve Gemini token usage and estimated API costs for a learner."
)
def get_user_usage_api(user_id: str):

    try:
        return user_usage_controller(user_id)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve learner usage"
        )


@router.get(
    "/conversation/{conversation_id}",
    response_model=list[UsageRecordResponse],
    summary="Get conversation usage",
    description="Retrieve Gemini token usage and estimated API costs for a conversation."
)
def get_conversation_usage_api(conversation_id: str):

    try:
        return conversation_usage_controller(conversation_id)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve conversation usage"
        )


@router.get(
    "/summary",
    response_model=UsageSummaryResponse,
    summary="Get platform usage summary",
    description="Retrieve overall Gemini API requests, token consumption, and estimated costs."
)
def get_platform_usage_api():

    try:
        return platform_usage_controller()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve platform usage summary"
        )

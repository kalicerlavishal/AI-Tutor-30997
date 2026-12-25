
from app.services.usage_service import (
    get_user_usage,
    get_conversation_usage,
    get_platform_usage_summary
)


def user_usage_controller(user_id: str):

    try:
        return get_user_usage(user_id)

    except Exception as e:
        raise Exception(f"Unable to retrieve user usage: {str(e)}")


def conversation_usage_controller(conversation_id: str):

    try:
        return get_conversation_usage(conversation_id)

    except Exception as e:
        raise Exception(
            f"Unable to retrieve conversation usage: {str(e)}"
        )


def platform_usage_controller():

    try:
        return get_platform_usage_summary()

    except Exception as e:
        raise Exception(
            f"Unable to retrieve platform usage: {str(e)}"
        )
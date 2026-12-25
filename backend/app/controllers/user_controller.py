from fastapi import HTTPException, status

from app.schemas.user_schema import (
    UserRegisterRequest,
    UserResponse
)
from app.services.user_service import register_user


def register_user_controller(user_data: UserRegisterRequest):
    try:
        return register_user(user_data)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to register user"
        )
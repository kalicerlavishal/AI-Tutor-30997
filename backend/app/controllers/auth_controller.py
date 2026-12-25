from fastapi import HTTPException, status

from app.services.auth_service import login_user
from app.schemas.user_schema import UserLoginRequest


def login_user_controller(login_data: UserLoginRequest):

    try:
        user = login_user(
            username=login_data.username,
            password=login_data.password
        )

        return {
            "success": True,
            "message": "Login successful",
            "user": user
        }

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to process login"
        )
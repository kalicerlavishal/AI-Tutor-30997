from fastapi import APIRouter

from app.schemas.user_schema import (
    UserLoginRequest,
    UserLoginResponse
)
from app.controllers.auth_controller import (
    login_user_controller
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/login",
    response_model=UserLoginResponse,
    summary="User login",
    description="Validates the user's username and password and returns the user profile with their assigned role. JWT authentication is not included at this stage."
)
def login_user(login_data: UserLoginRequest):
    return login_user_controller(login_data)
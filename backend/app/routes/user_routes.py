from fastapi import APIRouter, status

from app.schemas.user_schema import (
    UserRegisterRequest,
    UserResponse
)
from app.controllers.user_controller import (
    register_user_controller
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new learner",
    description="Creates a learner account after validating the registration details and checking for duplicate email and username."
)
def register_user(user_data: UserRegisterRequest):
    return register_user_controller(user_data)
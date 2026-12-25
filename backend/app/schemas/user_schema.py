from pydantic import BaseModel, Field


class UserRegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    gender: str
    location: str
    email: str
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8)
    contact_number: str


class UserResponse(BaseModel):
    id: str
    full_name: str
    gender: str
    location: str
    email: str
    username: str
    contact_number: str
    role: str
    is_active: bool

class UserLoginRequest(BaseModel):
    username: str
    password: str


class UserLoginResponse(BaseModel):
    success: bool
    message: str
    user: UserResponse
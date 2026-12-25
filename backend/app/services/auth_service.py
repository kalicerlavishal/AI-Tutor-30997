from app.repositories import user_repository
from app.core.security import verify_password


def login_user(username: str, password: str):

    # Find user by username
    user = user_repository.find_user_by_username(username)

    if not user:
        raise ValueError("Invalid username or password")

    # Check account status
    if not user.get("is_active", False):
        raise ValueError("User account is inactive")

    # Verify password
    if not verify_password(password, user["password_hash"]):
        raise ValueError("Invalid username or password")

    # Return user profile
    return {
        "id": str(user["_id"]),
        "full_name": user["full_name"],
        "gender": user["gender"],
        "location": user["location"],
        "email": user["email"],
        "username": user["username"],
        "contact_number": user["contact_number"],
        "role": user["role"],
        "is_active": user["is_active"]
    }
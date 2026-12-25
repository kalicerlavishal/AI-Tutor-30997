
from datetime import datetime, timezone


def create_user_document(
    full_name: str,
    gender: str,
    location: str,
    email: str,
    username: str,
    password_hash: str,
    contact_number: str,
    role: str = "learner"
):
    current_time = datetime.now(timezone.utc)

    return {
        "full_name": full_name,
        "gender": gender,
        "location": location,
        "email": email,
        "username": username,
        "password_hash": password_hash,
        "contact_number": contact_number,
        "role": role,
        "is_active": True,
        "created_at": current_time,
        "updated_at": current_time
    }

from app.models.user_model import create_user_document
from app.repositories import user_repository
from app.core.security import hash_password


def register_user(user_data):
    # Check duplicate email
    existing_email = user_repository.find_user_by_email(
        user_data.email
    )

    if existing_email:
        raise ValueError("Email already registered")

    # Check duplicate username
    existing_username = user_repository.find_user_by_username(
        user_data.username
    )

    if existing_username:
        raise ValueError("Username already taken")

    # Hash password
    hashed_password = hash_password(user_data.password)

    # Create MongoDB document
    user_document = create_user_document(
        full_name=user_data.full_name,
        gender=user_data.gender,
        location=user_data.location,
        email=user_data.email,
        username=user_data.username,
        password_hash=hashed_password,
        contact_number=user_data.contact_number,
        role="learner"
    )

    # Save user
    user_id = user_repository.create_user(user_document)

    return {
        "id": str(user_id),
        "full_name": user_data.full_name,
        "gender": user_data.gender,
        "location": user_data.location,
        "email": user_data.email,
        "username": user_data.username,
        "contact_number": user_data.contact_number,
        "role": "learner",
        "is_active": True
    }
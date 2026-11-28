"""Business logic services for user operations."""

from dto.dto import User
from models.model import fake_database


def create_user_service(user: User) -> int:
    """Validate email uniqueness and store a new user in fake_database."""
    existing_emails = [record["email"] for record in fake_database.values()]
    if user.email in existing_emails:
        raise ValueError("Email already exists")

    new_user_id = max(fake_database.keys()) + 1
    fake_database[new_user_id] = {
        "name": user.name,
        "age": user.age,
        "email": user.email,
        "role": user.role.value,
    }
    return new_user_id

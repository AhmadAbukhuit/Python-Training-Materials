"""Business logic services for user operations."""

from dto.dto import User
from models.model import fake_database  # noqa: F401


def create_user_service(user: User) -> int:
    """Validate and save a new user into fake_database.

    Step 4:
    1. Check if `user.email` already exists in `fake_database.values()`.
       If it exists, raise `ValueError("Email already exists")`.
    2. Compute `new_user_id = max(fake_database.keys()) + 1`.
    3. Store the user dictionary in `fake_database[new_user_id]`.
    4. Return `new_user_id`.
    """
    # TODO: Implement user creation logic

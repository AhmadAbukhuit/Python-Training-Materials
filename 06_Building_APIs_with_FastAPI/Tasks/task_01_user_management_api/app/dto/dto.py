"""Data Transfer Objects (Enums and Pydantic schemas)."""

from enum import Enum

from pydantic import BaseModel


# Step 3.1: Define `UserRole(str, Enum)` with ADMIN, USER, GUEST
class UserRole(str, Enum):
    """Allowed user roles."""

    # TODO: Add ADMIN = "admin", USER = "user", GUEST = "guest"


# Step 3.2: Define `ResponseCode(str, Enum)` with SUCCESS, CREATED, NOT_FOUND, ERROR
class ResponseCode(str, Enum):
    """Standard API response codes."""

    # TODO: Add SUCCESS = "200", CREATED = "201", NOT_FOUND = "404", ERROR = "500"


# Step 3.3: Define `ResponseStatus(str, Enum)` with SUCCESS, ERROR, PENDING
class ResponseStatus(str, Enum):
    """Standard API response statuses."""

    # TODO: Add SUCCESS = "success", ERROR = "error", PENDING = "pending"


# Step 3.4: Define `User(BaseModel)` with name, age, email, role
class User(BaseModel):
    """Request schema for creating a user."""

    # TODO: Add fields: name (str), age (int), email (str), role (UserRole)


# Step 3.5: Define `Response(BaseModel)` with code, status, message, data
class Response(BaseModel):
    """Standard JSON response wrapper."""

    # TODO: Add fields: code, status, message, data (dict | None = None)

"""Data Transfer Objects (Enums and Pydantic schemas)."""

from enum import Enum

from pydantic import BaseModel


class UserRole(str, Enum):
    """Allowed user roles."""

    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


class ResponseCode(str, Enum):
    """Standard API response codes."""

    SUCCESS = "200"
    CREATED = "201"
    NOT_FOUND = "404"
    ERROR = "500"


class ResponseStatus(str, Enum):
    """Standard API response statuses."""

    SUCCESS = "success"
    ERROR = "error"
    PENDING = "pending"


class User(BaseModel):
    """Request schema for creating a user."""

    name: str
    age: int
    email: str
    role: UserRole


class Response(BaseModel):
    """Standard JSON response wrapper."""

    code: ResponseCode
    status: ResponseStatus
    message: str
    data: dict | None = None

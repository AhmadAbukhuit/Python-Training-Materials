"""API route handlers for user management endpoints."""

from fastapi import APIRouter, HTTPException, Path, Query, status  # noqa: F401

from dto.dto import Response, ResponseCode, ResponseStatus, User, UserRole  # noqa: F401
from models.model import fake_database  # noqa: F401
from services.service import create_user_service  # noqa: F401

router = APIRouter()

# Point 5.1: GET / -> Root welcome endpoint

# Point 5.2: GET /user/ -> List users with limit, offset, active query params

# Point 5.3: GET /user/{user_id} -> Get a user by ID (raise 404 if missing)

# Point 5.4: GET /user/role/{role} -> Filter users by UserRole Enum

# Point 5.5: GET /user/{user_id}/details -> Validate Path(ge=1, le=10000) and Query(min_length=3, max_length=50)

# Point 5.6: POST /user/ -> Validate email, handle duplicate ValueError with 400, return 201 Created

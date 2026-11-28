"""API route handlers for user management endpoints."""

from fastapi import APIRouter, HTTPException, Path, Query, status

from dto.dto import Response, ResponseCode, ResponseStatus, User, UserRole
from models.model import fake_database
from services.service import create_user_service

router = APIRouter()


@router.get("/", status_code=status.HTTP_200_OK)
def read_root():
    """Root endpoint welcoming clients to the API service."""
    return {"message": "Welcome to the Fleet Management API", "status": "online"}


@router.get("/user/", status_code=status.HTTP_200_OK)
def read_user_list(limit: int = 10, offset: int = 1, active: bool = True):
    """Retrieve a paginated list summary of users."""
    return {
        "message": "List of users",
        "status": "available",
        "limit": limit,
        "offset": offset,
        "active": active,
    }


@router.get("/user/{user_id}", status_code=status.HTTP_200_OK)
def read_user(user_id: int) -> Response:
    """Retrieve a single user by integer ID."""
    if user_id not in fake_database:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return Response(
        code=ResponseCode.SUCCESS,
        status=ResponseStatus.SUCCESS,
        message=f"User found: {fake_database[user_id]['name']}",
        data=fake_database[user_id],
    )


@router.get("/user/role/{role}", status_code=status.HTTP_200_OK)
def read_users_by_role(role: UserRole):
    """Retrieve users filtered by role enum."""
    return {"message": f"Users with role: {role.value}", "status": "available"}


@router.get("/user/{user_id}/details", status_code=status.HTTP_200_OK)
def read_user_details(
    user_id: int = Path(
        ...,
        title="The ID of the user to retrieve",
        description="The unique identifier of the user whose details are to be retrieved",
        ge=1,
        le=10000,
    ),
    search_term: str | None = Query(
        None,
        title="Search term for filtering user details",
        description="Optional search term to filter user details based on specific criteria",
        min_length=3,
        max_length=50,
    ),
) -> Response:
    """Retrieve detailed user information with validated path and query parameters."""
    return Response(
        code=ResponseCode.SUCCESS,
        status=ResponseStatus.SUCCESS,
        message=f"Detailed information for user id: {user_id}",
        data={"user_id": user_id, "search_term": search_term},
    )


@router.post("/user/", status_code=status.HTTP_201_CREATED)
def create_user(user: User) -> Response:
    """Create a new user after validating email format and uniqueness."""
    if "@" not in user.email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format",
        )

    try:
        user_id = create_user_service(user)
    except ValueError as err:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(err),
        ) from err

    return Response(
        code=ResponseCode.CREATED,
        status=ResponseStatus.SUCCESS,
        message=f"User created successfully with ID: {user_id}",
        data={"user_id": user_id},
    )

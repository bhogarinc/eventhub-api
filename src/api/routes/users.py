"""User management routes."""
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas.users import UserProfileUpdate, UserResponse
from src.config.database import get_db
from src.services.user_service import UserService

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    db: AsyncSession = Depends(get_db),
) -> UserResponse:
    """Get current authenticated user profile."""
    user_service = UserService(db)
    # TODO: Get current user from JWT token
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Authentication pending",
    )


@router.patch("/me", response_model=UserResponse)
async def update_profile(
    profile_data: UserProfileUpdate,
    db: AsyncSession = Depends(get_db),
) -> UserResponse:
    """Update current user profile."""
    user_service = UserService(db)
    # TODO: Implement with authentication
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Authentication pending",
    )


@router.get("/{user_id}/events")
async def get_user_events(
    user_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> list[dict]:
    """Get events created by or RSVP'd to by user."""
    user_service = UserService(db)
    return await user_service.get_user_events(user_id)

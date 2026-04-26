"""User schemas."""
from pydantic import BaseModel, EmailStr, Field

from src.api.schemas.base import TimestampMixin, UUIDMixin


class UserProfileBase(BaseModel):
    """Base user profile schema."""
    full_name: str = Field(..., min_length=1, max_length=255)
    bio: str | None = Field(default=None, max_length=1000)
    phone: str | None = Field(default=None, max_length=20)
    avatar_url: str | None = None


class UserProfileUpdate(BaseModel):
    """User profile update schema."""
    full_name: str | None = Field(default=None, min_length=1, max_length=255)
    bio: str | None = Field(default=None, max_length=1000)
    phone: str | None = Field(default=None, max_length=20)
    avatar_url: str | None = None


class UserResponse(UserProfileBase, UUIDMixin, TimestampMixin):
    """User response schema."""
    email: EmailStr
    is_active: bool
    is_verified: bool

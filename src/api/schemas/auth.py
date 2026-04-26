"""Authentication schemas."""
from pydantic import BaseModel, EmailStr, Field

from src.api.schemas.base import UUIDMixin


class UserBase(BaseModel):
    """Base user schema."""
    email: EmailStr
    full_name: str = Field(..., min_length=1, max_length=255)


class UserCreate(UserBase):
    """User registration schema."""
    password: str = Field(..., min_length=8, max_length=128)


class UserLogin(BaseModel):
    """User login schema."""
    email: EmailStr
    password: str


class UserResponse(UserBase, UUIDMixin):
    """User response schema."""
    is_active: bool
    is_verified: bool


class Token(BaseModel):
    """JWT token response schema."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenPayload(BaseModel):
    """JWT token payload schema."""
    sub: str | None = None
    exp: int | None = None
    type: str | None = None

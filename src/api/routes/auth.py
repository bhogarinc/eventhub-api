"""Authentication routes."""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas.auth import Token, UserCreate, UserLogin, UserResponse
from src.config.database import get_db
from src.services.auth_service import AuthService

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db),
) -> UserResponse:
    """Register a new user."""
    auth_service = AuthService(db)
    return await auth_service.register_user(user_data)


@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
) -> Token:
    """Authenticate user and return access token."""
    auth_service = AuthService(db)
    return await auth_service.authenticate_user(form_data.username, form_data.password)


@router.post("/refresh", response_model=Token)
async def refresh_token(
    refresh_token: str,
    db: AsyncSession = Depends(get_db),
) -> Token:
    """Refresh access token."""
    auth_service = AuthService(db)
    return await auth_service.refresh_access_token(refresh_token)


@router.post("/logout")
async def logout(
    token: str,
    db: AsyncSession = Depends(get_db),
) -> dict[str, str]:
    """Logout user and invalidate token."""
    auth_service = AuthService(db)
    await auth_service.logout_user(token)
    return {"message": "Successfully logged out"}

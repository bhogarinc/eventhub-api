"""Unit tests for authentication service."""
import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas.auth import UserCreate
from src.services.auth_service import AuthService


@pytest.mark.asyncio
async def test_password_hashing():
    """Test password hashing and verification."""
    # Mock database session
    class MockDB:
        pass
    
    service = AuthService(MockDB())  # type: ignore
    password = "SecureP@ss123"
    
    hashed = service.get_password_hash(password)
    assert hashed != password
    assert service.verify_password(password, hashed)
    assert not service.verify_password("wrongpassword", hashed)


@pytest.mark.asyncio
async def test_token_creation():
    """Test JWT token creation."""
    class MockDB:
        pass
    
    service = AuthService(MockDB())  # type: ignore
    
    access_token = service.create_access_token("user-123")
    refresh_token = service.create_refresh_token("user-123")
    
    assert access_token
    assert refresh_token
    assert access_token != refresh_token

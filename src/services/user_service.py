"""User service."""
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.services.base_service import BaseService


class UserService(BaseService):
    """Service for user operations."""
    
    async def get_user_events(self, user_id: UUID) -> list[dict]:
        """Get events created by or RSVP'd to by user."""
        # TODO: Implement
        return []

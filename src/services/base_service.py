"""Base service class with common functionality."""
from typing import Generic, TypeVar

from sqlalchemy.ext.asyncio import AsyncSession

ModelType = TypeVar("ModelType")


class BaseService(Generic[ModelType]):
    """Base service with common CRUD operations."""
    
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
    
    async def commit(self) -> None:
        """Commit database transaction."""
        await self.db.commit()
    
    async def rollback(self) -> None:
        """Rollback database transaction."""
        await self.db.rollback()

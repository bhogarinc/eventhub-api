"""Health check routes."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.config.database import get_db, engine

router = APIRouter()


@router.get("")
async def health_check() -> dict[str, str]:
    """Basic health check."""
    return {"status": "healthy", "service": "eventhub-api"}


@router.get("/ready")
async def readiness_check(db: AsyncSession = Depends(get_db)) -> dict[str, str | bool]:
    """Readiness probe - checks database connectivity."""
    try:
        # Simple query to verify DB connection
        from sqlalchemy import text
        await db.execute(text("SELECT 1"))
        return {"ready": True, "database": "connected"}
    except Exception as e:
        return {"ready": False, "database": "disconnected", "error": str(e)}


@router.get("/live")
async def liveness_check() -> dict[str, str]:
    """Liveness probe."""
    return {"alive": "true"}

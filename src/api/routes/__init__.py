"""API routes module."""
from fastapi import APIRouter

from src.api.routes import auth, events, health, users, venues

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(events.router, prefix="/events", tags=["events"])
api_router.include_router(venues.router, prefix="/venues", tags=["venues"])
api_router.include_router(health.router, prefix="/health", tags=["health"])

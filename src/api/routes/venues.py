"""Venue management routes."""
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas.venues import VenueCreate, VenueResponse, VenueUpdate
from src.config.database import get_db
from src.services.venue_service import VenueService

router = APIRouter()


@router.get("", response_model=list[VenueResponse])
async def list_venues(
    search: str | None = Query(None, description="Search by name or address"),
    city: str | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> list[VenueResponse]:
    """List venues with optional filtering."""
    venue_service = VenueService(db)
    return await venue_service.get_venues(search, city, page, page_size)


@router.post("", response_model=VenueResponse, status_code=status.HTTP_201_CREATED)
async def create_venue(
    venue_data: VenueCreate,
    db: AsyncSession = Depends(get_db),
) -> VenueResponse:
    """Create a new venue."""
    venue_service = VenueService(db)
    return await venue_service.create_venue(venue_data)


@router.get("/{venue_id}", response_model=VenueResponse)
async def get_venue(
    venue_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> VenueResponse:
    """Get venue by ID."""
    venue_service = VenueService(db)
    venue = await venue_service.get_venue_by_id(venue_id)
    if not venue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venue not found",
        )
    return venue


@router.patch("/{venue_id}", response_model=VenueResponse)
async def update_venue(
    venue_id: UUID,
    venue_data: VenueUpdate,
    db: AsyncSession = Depends(get_db),
) -> VenueResponse:
    """Update venue details."""
    venue_service = VenueService(db)
    return await venue_service.update_venue(venue_id, venue_data)


@router.delete("/{venue_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_venue(
    venue_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a venue."""
    venue_service = VenueService(db)
    await venue_service.delete_venue(venue_id)


@router.get("/{venue_id}/events")
async def get_venue_events(
    venue_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> list[dict]:
    """Get all events at a specific venue."""
    venue_service = VenueService(db)
    return await venue_service.get_venue_events(venue_id)

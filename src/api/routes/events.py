"""Event management routes."""
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas.events import (
    EventCreate,
    EventFilter,
    EventListResponse,
    EventResponse,
    EventUpdate,
    RSVPStatus,
)
from src.config.database import get_db
from src.services.event_service import EventService

router = APIRouter()


@router.get("", response_model=EventListResponse)
async def list_events(
    filters: Annotated[EventFilter, Depends()],
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> EventListResponse:
    """List events with filtering, pagination, and search."""
    event_service = EventService(db)
    return await event_service.get_events(filters, page, page_size)


@router.post("", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(
    event_data: EventCreate,
    db: AsyncSession = Depends(get_db),
) -> EventResponse:
    """Create a new event."""
    event_service = EventService(db)
    return await event_service.create_event(event_data)


@router.get("/{event_id}", response_model=EventResponse)
async def get_event(
    event_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> EventResponse:
    """Get event by ID."""
    event_service = EventService(db)
    event = await event_service.get_event_by_id(event_id)
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found",
        )
    return event


@router.patch("/{event_id}", response_model=EventResponse)
async def update_event(
    event_id: UUID,
    event_data: EventUpdate,
    db: AsyncSession = Depends(get_db),
) -> EventResponse:
    """Update event details."""
    event_service = EventService(db)
    return await event_service.update_event(event_id, event_data)


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(
    event_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete an event."""
    event_service = EventService(db)
    await event_service.delete_event(event_id)


@router.post("/{event_id}/rsvp", response_model=dict[str, str])
async def rsvp_to_event(
    event_id: UUID,
    status: RSVPStatus,
    db: AsyncSession = Depends(get_db),
) -> dict[str, str]:
    """RSVP to an event."""
    event_service = EventService(db)
    await event_service.update_rsvp(event_id, status)
    return {"message": f"RSVP updated to {status.value}"}


@router.get("/{event_id}/attendees", response_model=list[dict])
async def get_event_attendees(
    event_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> list[dict]:
    """Get list of event attendees."""
    event_service = EventService(db)
    return await event_service.get_attendees(event_id)


@router.get("/calendar/{year}/{month}")
async def get_calendar_events(
    year: int,
    month: int,
    db: AsyncSession = Depends(get_db),
) -> list[dict]:
    """Get events for calendar view."""
    event_service = EventService(db)
    return await event_service.get_calendar_events(year, month)

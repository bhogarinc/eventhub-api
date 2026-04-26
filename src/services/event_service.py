"""Event service for business logic."""
from uuid import UUID

from sqlalchemy import and_, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas.events import (
    EventCreate,
    EventFilter,
    EventListResponse,
    EventResponse,
    EventUpdate,
    RSVPStatus,
)
from src.models.event import Event, EventAttendee, EventCategory, EventTag
from src.services.base_service import BaseService


class EventService(BaseService[Event]):
    """Service for event operations."""
    
    async def get_events(
        self,
        filters: EventFilter,
        page: int,
        page_size: int,
    ) -> EventListResponse:
        """Get events with filtering and pagination."""
        query = select(Event)
        
        # Apply filters
        if filters.search:
            search_term = f"%{filters.search}%"
            query = query.where(
                or_(
                    Event.title.ilike(search_term),
                    Event.description.ilike(search_term),
                )
            )
        
        if filters.category_id:
            query = query.join(Event.categories).where(
                EventCategory.id == filters.category_id
            )
        
        if filters.start_date:
            query = query.where(Event.start_time >= filters.start_date)
        
        if filters.end_date:
            query = query.where(Event.end_time <= filters.end_date)
        
        if filters.status:
            query = query.where(Event.status == filters.status)
        
        if filters.is_public is not None:
            query = query.where(Event.is_public == filters.is_public)
        
        # Get total count
        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self.db.execute(count_query)
        total = total_result.scalar()
        
        # Apply pagination
        query = query.offset((page - 1) * page_size).limit(page_size)
        
        result = await self.db.execute(query)
        events = result.scalars().all()
        
        return EventListResponse(
            items=[EventResponse.model_validate(e) for e in events],
            total=total,
            page=page,
            page_size=page_size,
            pages=(total + page_size - 1) // page_size,
        )
    
    async def create_event(self, event_data: EventCreate) -> EventResponse:
        """Create a new event."""
        event = Event(
            title=event_data.title,
            description=event_data.description,
            start_time=event_data.start_time,
            end_time=event_data.end_time,
            timezone=event_data.timezone,
            capacity=event_data.capacity,
            is_public=event_data.is_public,
            status=event_data.status,
            recurrence=event_data.recurrence,
            recurrence_end_date=event_data.recurrence_end_date,
            venue_id=event_data.venue_id,
            organizer_id=UUID("[CARD_REDACTED]-[CARD_REDACTED]"),  # TODO: From auth
        )
        
        # Add categories
        if event_data.category_ids:
            categories_result = await self.db.execute(
                select(EventCategory).where(
                    EventCategory.id.in_(event_data.category_ids)
                )
            )
            event.categories = categories_result.scalars().all()
        
        # Add tags
        if event_data.tag_ids:
            tags_result = await self.db.execute(
                select(EventTag).where(EventTag.id.in_(event_data.tag_ids))
            )
            event.tags = tags_result.scalars().all()
        
        self.db.add(event)
        await self.db.commit()
        await self.db.refresh(event)
        
        return EventResponse.model_validate(event)
    
    async def get_event_by_id(self, event_id: UUID) -> EventResponse | None:
        """Get event by ID."""
        result = await self.db.execute(
            select(Event).where(Event.id == event_id)
        )
        event = result.scalar_one_or_none()
        return EventResponse.model_validate(event) if event else None
    
    async def update_event(
        self,
        event_id: UUID,
        event_data: EventUpdate,
    ) -> EventResponse:
        """Update event."""
        result = await self.db.execute(
            select(Event).where(Event.id == event_id)
        )
        event = result.scalar_one_or_none()
        
        if not event:
            raise ValueError("Event not found")
        
        update_data = event_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            if field not in ["category_ids", "tag_ids"]:
                setattr(event, field, value)
        
        await self.db.commit()
        await self.db.refresh(event)
        
        return EventResponse.model_validate(event)
    
    async def delete_event(self, event_id: UUID) -> None:
        """Delete event."""
        result = await self.db.execute(
            select(Event).where(Event.id == event_id)
        )
        event = result.scalar_one_or_none()
        
        if event:
            await self.db.delete(event)
            await self.db.commit()
    
    async def update_rsvp(self, event_id: UUID, status: RSVPStatus) -> None:
        """Update RSVP status for an event."""
        # TODO: Implement with current user from auth
        pass
    
    async def get_attendees(self, event_id: UUID) -> list[dict]:
        """Get event attendees."""
        result = await self.db.execute(
            select(EventAttendee).where(EventAttendee.event_id == event_id)
        )
        attendees = result.scalars().all()
        return [{"user_id": str(a.user_id), "status": a.status} for a in attendees]
    
    async def get_calendar_events(self, year: int, month: int) -> list[dict]:
        """Get events for calendar view."""
        from datetime import datetime
        
        start_date = datetime(year, month, 1)
        if month == 12:
            end_date = datetime(year + 1, 1, 1)
        else:
            end_date = datetime(year, month + 1, 1)
        
        result = await self.db.execute(
            select(Event).where(
                and_(
                    Event.start_time >= start_date,
                    Event.start_time < end_date,
                    Event.is_public == True,
                )
            )
        )
        events = result.scalars().all()
        
        return [
            {
                "id": str(e.id),
                "title": e.title,
                "start": e.start_time.isoformat(),
                "end": e.end_time.isoformat(),
                "status": e.status,
            }
            for e in events
        ]

"""Venue service."""
from uuid import UUID

from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.schemas.venues import VenueCreate, VenueResponse, VenueUpdate
from src.models.venue import Venue
from src.services.base_service import BaseService


class VenueService(BaseService[Venue]):
    """Service for venue operations."""
    
    async def get_venues(
        self,
        search: str | None,
        city: str | None,
        page: int,
        page_size: int,
    ) -> list[VenueResponse]:
        """Get venues with filtering."""
        query = select(Venue)
        
        if search:
            search_term = f"%{search}%"
            query = query.where(
                or_(
                    Venue.name.ilike(search_term),
                    Venue.address.ilike(search_term),
                )
            )
        
        if city:
            query = query.where(Venue.city.ilike(f"%{city}%"))
        
        query = query.offset((page - 1) * page_size).limit(page_size)
        
        result = await self.db.execute(query)
        venues = result.scalars().all()
        return [VenueResponse.model_validate(v) for v in venues]
    
    async def create_venue(self, venue_data: VenueCreate) -> VenueResponse:
        """Create a new venue."""
        venue = Venue(**venue_data.model_dump())
        self.db.add(venue)
        await self.db.commit()
        await self.db.refresh(venue)
        return VenueResponse.model_validate(venue)
    
    async def get_venue_by_id(self, venue_id: UUID) -> VenueResponse | None:
        """Get venue by ID."""
        result = await self.db.execute(
            select(Venue).where(Venue.id == venue_id)
        )
        venue = result.scalar_one_or_none()
        return VenueResponse.model_validate(venue) if venue else None
    
    async def update_venue(
        self,
        venue_id: UUID,
        venue_data: VenueUpdate,
    ) -> VenueResponse:
        """Update venue."""
        result = await self.db.execute(
            select(Venue).where(Venue.id == venue_id)
        )
        venue = result.scalar_one_or_none()
        
        if not venue:
            raise ValueError("Venue not found")
        
        update_data = venue_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(venue, field, value)
        
        await self.db.commit()
        await self.db.refresh(venue)
        return VenueResponse.model_validate(venue)
    
    async def delete_venue(self, venue_id: UUID) -> None:
        """Delete venue."""
        result = await self.db.execute(
            select(Venue).where(Venue.id == venue_id)
        )
        venue = result.scalar_one_or_none()
        
        if venue:
            await self.db.delete(venue)
            await self.db.commit()
    
    async def get_venue_events(self, venue_id: UUID) -> list[dict]:
        """Get events at a venue."""
        from src.models.event import Event
        
        result = await self.db.execute(
            select(Event).where(
                and_(
                    Event.venue_id == venue_id,
                    Event.is_public == True,
                )
            )
        )
        events = result.scalars().all()
        return [{"id": str(e.id), "title": e.title} for e in events]

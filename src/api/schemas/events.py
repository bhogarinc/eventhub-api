"""Event schemas."""
from datetime import datetime
from enum import Enum
from typing import List, Optional
from uuid import UUID
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator

from src.api.schemas.base import TimestampMixin, UUIDMixin


class EventStatus(str, Enum):
    """Event status enumeration."""
    DRAFT = "draft"
    PUBLISHED = "published"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class RSVPStatus(str, Enum):
    """RSVP status enumeration."""
    GOING = "going"
    MAYBE = "maybe"
    NOT_GOING = "not_going"
    PENDING = "pending"


class RecurrenceType(str, Enum):
    """Event recurrence type."""
    NONE = "none"
    DAILY = "daily"
    WEEKLY = "weekly"
    BIWEEKLY = "biweekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


class EventCategoryBase(BaseModel):
    """Base event category schema."""
    name: str = Field(..., min_length=1, max_length=100)
    color: str = Field(default="#3B82F6", pattern=r"^#[0-9A-Fa-f]{6}$")


class EventCategoryResponse(EventCategoryBase, UUIDMixin):
    """Event category response schema."""
    pass


class EventTagBase(BaseModel):
    """Base event tag schema."""
    name: str = Field(..., min_length=1, max_length=50)


class EventTagResponse(EventTagBase, UUIDMixin):
    """Event tag response schema."""
    pass


class VenueInfo(BaseModel):
    """Venue information for events."""
    id: UUID
    name: str
    address: str
    city: str


class EventBase(BaseModel):
    """Base event schema."""
    title: str = Field(..., min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=5000)
    start_time: datetime
    end_time: datetime
    timezone: str = Field(default="UTC")
    capacity: int | None = Field(default=None, ge=1)
    is_public: bool = True
    status: EventStatus = EventStatus.DRAFT
    recurrence: RecurrenceType = RecurrenceType.NONE
    recurrence_end_date: datetime | None = None
    venue_id: UUID | None = None
    category_ids: list[UUID] = []
    tag_ids: list[UUID] = []


class EventCreate(EventBase):
    """Event creation schema."""
    
    @field_validator("end_time")
    @classmethod
    def end_time_after_start_time(cls, v: datetime, info) -> datetime:
        """Validate end_time is after start_time."""
        if "start_time" in info.data and v <= info.data["start_time"]:
            raise ValueError("end_time must be after start_time")
        return v


class EventUpdate(BaseModel):
    """Event update schema."""
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None
    timezone: str | None = None
    capacity: int | None = Field(default=None, ge=1)
    is_public: bool | None = None
    status: EventStatus | None = None
    recurrence: RecurrenceType | None = None
    recurrence_end_date: datetime | None = None
    venue_id: UUID | None = None
    category_ids: list[UUID] | None = None
    tag_ids: list[UUID] | None = None


class EventResponse(EventBase, UUIDMixin, TimestampMixin):
    """Event response schema."""
    model_config = ConfigDict(from_attributes=True)
    
    organizer_id: UUID
    venue: VenueInfo | None = None
    categories: list[EventCategoryResponse] = []
    tags: list[EventTagResponse] = []
    attendee_count: int = 0
    is_full: bool = False


class EventListResponse(BaseModel):
    """Paginated event list response."""
    items: list[EventResponse]
    total: int
    page: int
    page_size: int
    pages: int


class EventFilter(BaseModel):
    """Event filter parameters."""
    search: str | None = None
    category_id: UUID | None = None
    tag_id: UUID | None = None
    venue_id: UUID | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    status: EventStatus | None = None
    is_public: bool | None = None
    organizer_id: UUID | None = None

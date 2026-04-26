"""Venue schemas."""
from pydantic import BaseModel, Field

from src.api.schemas.base import TimestampMixin, UUIDMixin


class VenueBase(BaseModel):
    """Base venue schema."""
    name: str = Field(..., min_length=1, max_length=255)
    address: str = Field(..., min_length=1, max_length=500)
    city: str = Field(..., min_length=1, max_length=100)
    state: str | None = Field(default=None, max_length=100)
    country: str = Field(default="US", max_length=100)
    postal_code: str | None = Field(default=None, max_length=20)
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    capacity: int | None = Field(default=None, ge=1)
    description: str | None = Field(default=None, max_length=2000)
    website: str | None = Field(default=None, max_length=255)
    phone: str | None = Field(default=None, max_length=20)
    amenities: list[str] = []


class VenueCreate(VenueBase):
    """Venue creation schema."""
    pass


class VenueUpdate(BaseModel):
    """Venue update schema."""
    name: str | None = Field(default=None, min_length=1, max_length=255)
    address: str | None = Field(default=None, min_length=1, max_length=500)
    city: str | None = Field(default=None, min_length=1, max_length=100)
    state: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)
    postal_code: str | None = Field(default=None, max_length=20)
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    capacity: int | None = Field(default=None, ge=1)
    description: str | None = Field(default=None, max_length=2000)
    website: str | None = Field(default=None, max_length=255)
    phone: str | None = Field(default=None, max_length=20)
    amenities: list[str] | None = None


class VenueResponse(VenueBase, UUIDMixin, TimestampMixin):
    """Venue response schema."""
    pass

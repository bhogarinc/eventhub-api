"""Base schema classes."""
from datetime import datetime
from uuid import UUID
from typing import Optional

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """Base schema with common configuration."""
    model_config = ConfigDict(from_attributes=True)


class TimestampMixin(BaseSchema):
    """Mixin for timestamp fields."""
    created_at: datetime
    updated_at: datetime


class UUIDMixin(BaseSchema):
    """Mixin for UUID primary key."""
    id: UUID

"""Event models."""
import uuid
from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Table, Text
from sqlalchemy.orm import relationship
from src.config.database import Base


event_categories = Table(
    "event_categories_association", Base.metadata,
    Column("event_id", String(36), ForeignKey("events.id"), primary_key=True),
    Column("category_id", String(36), ForeignKey("event_categories.id"), primary_key=True),
)

event_tags = Table(
    "event_tags_association", Base.metadata,
    Column("event_id", String(36), ForeignKey("events.id"), primary_key=True),
    Column("tag_id", String(36), ForeignKey("event_tags.id"), primary_key=True),
)


class EventCategory(Base):
    __tablename__ = "event_categories"
    __allow_unmapped__ = True
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False, unique=True)
    color = Column(String(7), default="#3B82F6")
    created_at = Column(DateTime, default=datetime.utcnow)


class EventTag(Base):
    __tablename__ = "event_tags"
    __allow_unmapped__ = True
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(50), nullable=False, unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class Event(Base):
    """Event database model."""
    __tablename__ = "events"
    __allow_unmapped__ = True

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    start_time = Column(DateTime, nullable=False, index=True)
    end_time = Column(DateTime, nullable=False)
    timezone = Column(String(50), default="UTC")
    capacity = Column(Integer, nullable=True)
    is_public = Column(Boolean, default=True)
    status = Column(String(20), default="draft")
    recurrence = Column(String(20), default="none")
    recurrence_end_date = Column(DateTime, nullable=True)
    organizer_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    venue_id = Column(String(36), ForeignKey("venues.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    organizer = relationship("User", back_populates="organized_events")
    venue = relationship("Venue", back_populates="events")
    categories = relationship("EventCategory", secondary=event_categories)
    tags = relationship("EventTag", secondary=event_tags)
    attendees = relationship("EventAttendee", back_populates="event")

    def __repr__(self) -> str:
        return f"<Event {self.title}>"


class EventAttendee(Base):
    __tablename__ = "event_attendees"
    __allow_unmapped__ = True
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    event_id = Column(String(36), ForeignKey("events.id"), nullable=False)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    status = Column(String(20), default="pending")
    registered_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    event = relationship("Event", back_populates="attendees")
    user = relationship("User", back_populates="event_attendees")

"""Integration tests for events API."""
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_event(client: AsyncClient):
    """Test creating an event."""
    event_data = {
        "title": "Test Event",
        "description": "Test description",
        "start_time": "2024-06-15T10:00:00Z",
        "end_time": "2024-06-15T12:00:00Z",
        "timezone": "UTC",
        "capacity": 50,
        "is_public": True,
    }
    
    response = await client.post("/api/v1/events", json=event_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == event_data["title"]
    assert "id" in data


@pytest.mark.asyncio
async def test_list_events(client: AsyncClient):
    """Test listing events."""
    response = await client.get("/api/v1/events")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data

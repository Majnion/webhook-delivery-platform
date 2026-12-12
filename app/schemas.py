from pydantic import BaseModel, Field

class EventCreate(BaseModel):
    """Data that the client sends to POST /v1/events."""

    type: str = Field(..., pattern="^[a-z]+\.[a-z]+$")
    data: str = Field(..., min_length=1)

class EventAccepted(BaseModel):
    """Response returned after an event is accepted"""

    event_id: str
    status: str
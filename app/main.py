from fastapi import FastAPI
from uuid import uuid4

from app.schemas import EventAccepted, EventCreate

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "OK"}

@app.post("/v1/events", status_code=201, response_model=EventAccepted)
def create_event(event: EventCreate):
    event_id = str(uuid4())
    return {
        "event_id": event_id,
        'status': "accepted"
    }
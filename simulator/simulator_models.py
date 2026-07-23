from typing import List, Annotated, Literal
from datetime import datetime

from pydantic import BaseModel, BeforeValidator


class Session(BaseModel):
    session_id: int
    user_id: int
    city: str
    fallback_type: str

class Event(BaseModel):
    session_id: int
    timestamp: datetime
    event_type: Literal[
        "recommendation_shown",
        "hotel_click",
        "hotel_booking",
        "session_end"
    ]
    hotel_id: int | None = None

class SessionResult(BaseModel):
    session_id: int
    recommendation_count: int
    click_count: int
    has_booking: bool
    booking_count: int
    returned_next_day: bool
    session_duration_sec: float

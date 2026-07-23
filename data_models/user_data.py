from typing import List
from datetime import date

from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    home_city: str
    budget: str
    travel_style: str
    interests: List[str]
    family_mode: bool 

class UserHistory(BaseModel):
    user_id: int
    city: str
    trip_type: str
    tags_searched: List[str]
    hotel_id: int
    timestamp: date
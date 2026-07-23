from typing import List

from pydantic import BaseModel


class Hotel(BaseModel):
    id: int
    name: str
    city: str
    price_level: str
    tags: List[str]
    attendance: int
    rating: float
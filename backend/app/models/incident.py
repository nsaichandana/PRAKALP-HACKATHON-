from pydantic import BaseModel
from typing import List

class IncidentInput(BaseModel):
    disaster_type: str
    description: str
    location: str
    reporter_id: str
    zones: List[str]
    blocked_roads: int
    shelters: int
    ambulances: int
    population: int

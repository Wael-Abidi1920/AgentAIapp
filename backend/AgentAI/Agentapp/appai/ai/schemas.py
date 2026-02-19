from pydantic import BaseModel, Field
from typing import Optional


class ReservationRequest(BaseModel):
    action: str = Field(description="create or cancel")
    client_name: Optional[str] = None
    location: Optional[str] = None
    date: Optional[str] = None

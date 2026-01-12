from pydantic import BaseModel, Field
from typing import Optional

class ActivityCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)

class ActivityResponse(BaseModel):
    id: int
    name: str
    is_active: bool

    class Config:
        from_attributes = True

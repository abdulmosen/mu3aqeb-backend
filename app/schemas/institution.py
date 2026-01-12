from pydantic import BaseModel, EmailStr, Field
from typing import List


class InstitutionCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)
    owner_name: str = Field(..., min_length=2, max_length=255)
    phone: str = Field(..., min_length=8, max_length=20)
    email: EmailStr
    activities: List[int]


class InstitutionResponse(BaseModel):
    id: int
    name: str
    owner_name: str
    phone: str
    email: EmailStr
    is_active: bool

    class Config:
        from_attributes = True

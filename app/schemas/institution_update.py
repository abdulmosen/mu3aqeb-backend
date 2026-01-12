from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

class InstitutionUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=255)
    owner_name: Optional[str] = Field(None, min_length=2, max_length=255)
    phone: Optional[str] = Field(None, min_length=8, max_length=20)
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None
    activities: Optional[List[int]] = None

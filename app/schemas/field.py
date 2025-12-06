from pydantic import BaseModel
from typing import Optional

class FieldCreate(BaseModel):
    location: Optional[str] = None
    area: Optional[float] = None
    soil_type: Optional[str] = None

class FieldOut(BaseModel):
    id: int
    location: Optional[str]
    area: Optional[float]
    soil_type: Optional[str]

    class Config:
        orm_mode = True



from pydantic import BaseModel
from typing import Optional

class FarmerCreate(BaseModel):
    contact: str
    address: Optional[str] = None
    age: Optional[int] = None

class FarmerOut(BaseModel):
    id: int
    contact: str
    address: Optional[str]
    age: Optional[int]
    user_id: int

    model_config = {"from_attributes": True}

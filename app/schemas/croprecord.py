from pydantic import BaseModel
from typing import Optional

class CropCreate(BaseModel):
    field_id: int
    crop_name: str
    season: Optional[str] = None
    yield_amount: Optional[float] = None

class CropOut(BaseModel):
    id: int
    farmer_id: int
    field_id: int
    crop_name: str
    season: Optional[str]
    yield_amount: Optional[float]

    model_config = {"from_attributes": True}

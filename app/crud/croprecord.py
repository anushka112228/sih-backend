from sqlalchemy.orm import Session
from app.models.croprecord import CropRecord
from app.schemas.croprecord import CropCreate

def create_crop(db: Session, crop_in: CropCreate, farmer_id: int):
    crop = CropRecord(
        farmer_id=farmer_id,
        field_id=crop_in.field_id,
        crop_name=crop_in.crop_name,
        season=crop_in.season,
        yield_amount=crop_in.yield_amount
    )
    db.add(crop)
    db.commit()
    db.refresh(crop)
    return crop

def get_my_crops(db: Session, farmer_id: int):
    return db.query(CropRecord).filter(CropRecord.farmer_id == farmer_id).all()


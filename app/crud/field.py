from sqlalchemy.orm import Session
from app.models.field import Field
from app.schemas.field import FieldCreate

def create_field(db: Session, field_in: FieldCreate, farmer_id: int):
    field = Field(
        farmer_id=farmer_id,
        location=field_in.location,
        area=field_in.area,
        soil_type=field_in.soil_type
    )
    db.add(field)
    db.commit()
    db.refresh(field)
    return field

def get_fields(db: Session, farmer_id: int):
    return db.query(Field).filter(Field.farmer_id == farmer_id).all()

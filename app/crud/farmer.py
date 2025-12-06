from sqlalchemy.orm import Session
from app.models.farmer import Farmer
from app.schemas.farmer import FarmerCreate

def create_farmer(db: Session, farmer_in: FarmerCreate, user_id: int):
    farmer = Farmer(
        user_id=user_id,
        contact=farmer_in.contact,
        address=farmer_in.address,
        age=farmer_in.age
    )
    db.add(farmer)
    db.commit()
    db.refresh(farmer)
    return farmer

def get_my_farmer(db: Session, user_id: int):
    return db.query(Farmer).filter(Farmer.user_id == user_id).first()

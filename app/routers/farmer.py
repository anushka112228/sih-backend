from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.farmer import FarmerCreate, FarmerOut
from app.crud.farmer import create_farmer, get_my_farmer
from app.utils.deps import get_current_user

router = APIRouter(prefix="/farmer", tags=["farmer"])

@router.post("/create", response_model=FarmerOut)
def create_my_farmer(
    farmer: FarmerCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    existing = get_my_farmer(db, current_user.id)
    if existing:
        raise HTTPException(status_code=400, detail="Farmer already exists")

    return create_farmer(db, farmer, current_user.id)

@router.get("/me", response_model=FarmerOut)
def my_farmer_profile(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    farmer = get_my_farmer(db, current_user.id)
    if not farmer:
        raise HTTPException(status_code=404, detail="Farmer profile not found")

    return farmer

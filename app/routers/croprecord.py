from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.croprecord import CropCreate, CropOut
from app.crud.croprecord import create_crop, get_my_crops
from app.utils.deps import get_current_user
from app.db.session import get_db
from app.crud.farmer import get_my_farmer

# NEW: Import model for saving recommendation
from app.models.croprecord import CropRecord

router = APIRouter(prefix="/crop", tags=["Crop"])


# --------------------------------------------------
# CREATE CROP RECORD (existing)
# --------------------------------------------------
@router.post("/create", response_model=CropOut)
def create_crop_record(
    crop: CropCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    farmer = get_my_farmer(db, current_user.id)
    return create_crop(db, crop, farmer.id)


# --------------------------------------------------
# LIST CROP RECORDS (existing)
# --------------------------------------------------
@router.get("/list", response_model=list[CropOut])
def list_crop_records(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    farmer = get_my_farmer(db, current_user.id)
    return get_my_crops(db, farmer.id)


# --------------------------------------------------
# STEP 9 → MINIMAL RECOMMENDATION ENDPOINT
# --------------------------------------------------
@router.post("/recommend")
def recommend_crop(
    data: dict,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Minimal recommendation endpoint.
    Accepts JSON, saves simple record, returns dummy suggestion.
    """

    crop_name = data.get("crop", "Unknown Crop")

    # Save simple recommendation entry
    record = CropRecord(
        crop_name=crop_name,
        recommendation="Use balanced NPK fertilizer"
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "id": record.id,
        "crop": crop_name,
        "recommendation": record.recommendation
    }

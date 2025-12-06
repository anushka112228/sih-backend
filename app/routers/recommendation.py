from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.utils.deps import get_current_user

router = APIRouter(prefix="/recommend", tags=["Recommendation"])


@router.post("/")
def recommend_crop(
    request: dict,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    crop_type = request.get("crop_type")
    soil_type = request.get("soil_type")
    rainfall = request.get("rainfall")

    return {
        "recommended_crop": "Wheat",
        "received": {
            "crop_type": crop_type,
            "soil_type": soil_type,
            "rainfall": rainfall
        }
    }

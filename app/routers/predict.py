from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/predict", tags=["Predict"])

class PredictRequest(BaseModel):
    file_url: str

@router.post("/")
def predict_crop_health(data: PredictRequest):
    # ----------- MINIMAL DUMMY PREDICTION -----------
    # Later you will replace with actual ML model
    prediction = "Healthy Crop"

    return {
        "file_url": data.file_url,
        "prediction": prediction
    }

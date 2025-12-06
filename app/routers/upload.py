# app/routers/upload.py
import os, uuid
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter(prefix="/upload", tags=["upload"])

BASE_DIR = Path(__file__).resolve().parents[1]
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    try:
        ext = os.path.splitext(file.filename)[1]
        new_name = f"{uuid.uuid4().hex}{ext}"
        save_path = UPLOAD_DIR / new_name
        with open(save_path, "wb") as f:
            f.write(await file.read())
        return {"file_url": f"/uploads/{new_name}"}
    except Exception:
        raise HTTPException(500, "Upload failed")

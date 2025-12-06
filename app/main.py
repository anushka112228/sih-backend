from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from app.db.base import Base
from app.db.session import engine

# Existing routers
from app.routers import auth, farmer, field, croprecord
from app.core.config import settings

# -------- STEP 7 IMPORTS --------
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from app.routers.upload import router as upload_router

# -------- STEP 8 IMPORT --------
from app.routers.predict import router as predict_router

# -------- STEP 9 IMPORT --------
from app.routers.recommendation import router as recommendation_router


print("INFO: Creating tables...")
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)


# -----------------------------------------------------
# 100% WORKING OPENAPI WITH GLOBAL JWT BEARER SECURITY
# -----------------------------------------------------
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title=settings.PROJECT_NAME,
        version="1.0.0",
        description="API documentation",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT"
        }
    }

    for path in openapi_schema["paths"]:
        for method in openapi_schema["paths"][path]:
            openapi_schema["paths"][path][method]["security"] = [
                {"BearerAuth": []}
            ]

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi


# -----------------------------------------------------
# STEP 7 → MOUNT UPLOADS FOLDER
# -----------------------------------------------------
PROJECT_DIR = Path(__file__).resolve().parents[1]
UPLOAD_DIR = PROJECT_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app.mount(
    "/uploads",
    StaticFiles(directory=str(UPLOAD_DIR)),
    name="uploads"
)


# -----------------------------------------------------
# ROUTERS
# -----------------------------------------------------
app.include_router(auth.router)
app.include_router(farmer.router)
app.include_router(field.router)
app.include_router(croprecord.router)

# Step 7 upload router
app.include_router(upload_router)

# Step 8 prediction router
app.include_router(predict_router)

# Step 9 recommendation router
app.include_router(recommendation_router)

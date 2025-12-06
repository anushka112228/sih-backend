from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.field import FieldCreate, FieldOut
from app.crud.field import create_field, get_fields
from app.utils.deps import get_current_user
from app.db.session import get_db
from app.crud.farmer import get_my_farmer

router = APIRouter(prefix="/field", tags=["Field"])

@router.post("/create", response_model=FieldOut)
def create_field_for_farmer(
    field: FieldCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    farmer = get_my_farmer(db, current_user.id)
    return create_field(db, field, farmer.id)

@router.get("/list", response_model=list[FieldOut])
def list_my_fields(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    farmer = get_my_farmer(db, current_user.id)
    return get_fields(db, farmer.id)

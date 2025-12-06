from sqlalchemy import Column, Integer, ForeignKey, String, Float
from sqlalchemy.orm import relationship
from app.db.base import Base

class CropRecord(Base):
    __tablename__ = "crop_records"

    id = Column(Integer, primary_key=True, index=True)

    farmer_id = Column(Integer, ForeignKey("farmers.id"), nullable=False)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)

    crop_name = Column(String, nullable=False)
    season = Column(String, nullable=True)
    yield_amount = Column(Float, nullable=True)

    # relationships
    field = relationship("Field", back_populates="crops")
    farmer = relationship("Farmer", back_populates="crops")

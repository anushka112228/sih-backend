from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.db.base import Base

class Field(Base):
    __tablename__ = "fields"

    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("farmers.id"))
    location = Column(String, nullable=True)
    area = Column(Float, nullable=True)
    soil_type = Column(String, nullable=True)

    farmer = relationship("Farmer", back_populates="fields")
    crops = relationship("CropRecord", back_populates="field")


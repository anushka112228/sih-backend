# app/models/farmer.py
from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from app.db.base import Base

class Farmer(Base):
    __tablename__ = "farmers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    contact = Column(String, nullable=True)
    address = Column(String, nullable=True)
    age = Column(Integer, nullable=True)

    # relation to User
    user = relationship("User", back_populates="farmer")

    # MISSING RELATION — ADD THIS !!! 🔥🔥🔥
    fields = relationship("Field", back_populates="farmer")

    # If you have crop records directly under farmer (optional)
    # croprecords = relationship("CropRecord", back_populates="farmer")

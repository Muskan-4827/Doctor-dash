from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    disease = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    doctor_id = Column(Integer)
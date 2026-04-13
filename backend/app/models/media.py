from sqlalchemy import Column, Integer, String
from app.database import Base

class Media(Base):
    __tablename__ = "media"

    id = Column(Integer, primary_key=True)
    file_path = Column(String)
    status = Column(String, default="PENDING")
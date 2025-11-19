from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class GalleryPhoto(Base):
    """Gallery photo model"""
    __tablename__ = "gallery_photo"
    
    id = Column(Integer, primary_key=True, index=True)
    photo = Column(String(512), nullable=True)  # Path to photo
    meta_title = Column(String(255), nullable=True)
    meta_description = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    alt = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)


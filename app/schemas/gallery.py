from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class GalleryPhotoResponse(BaseModel):
    """Gallery photo response schema"""
    id: int
    photo: Optional[str] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    created_at: datetime
    alt: Optional[str] = None
    is_active: bool
    
    class Config:
        from_attributes = True


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.gallery import GalleryPhoto
from app.schemas.gallery import GalleryPhotoResponse

router = APIRouter()


@router.get(
    "/gallery-photo",
    response_model=List[GalleryPhotoResponse],
    summary="Get gallery photos",
    description="Get active gallery photos",
    tags=["Gallery"]
)
async def get_gallery_photos(db: Session = Depends(get_db)):
    """Get active gallery photos"""
    gallery_photos = db.query(GalleryPhoto).filter(GalleryPhoto.is_active).all()
    if not gallery_photos:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gallery photos not found"
        )
    return gallery_photos


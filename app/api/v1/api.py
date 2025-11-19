from fastapi import APIRouter

from app.api.v1.endpoints import contact, gallery

api_router = APIRouter()

api_router.include_router(contact.router, prefix="", tags=["Contact"])
api_router.include_router(gallery.router, prefix="", tags=["Gallery"])


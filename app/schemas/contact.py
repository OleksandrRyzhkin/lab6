from pydantic import BaseModel, EmailStr
from typing import Optional


class ContactInfoResponse(BaseModel):
    """Contact info response schema"""
    id: int
    email: Optional[str] = None
    phone: Optional[str] = None
    facebook: Optional[str] = None
    whatsapp: Optional[str] = None
    cart_link: Optional[str] = None
    address: Optional[str] = None
    reviews_link: Optional[str] = None
    
    class Config:
        from_attributes = True


class ContactFormCreate(BaseModel):
    """Contact form creation schema"""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    message: Optional[str] = None


class ContactFormResponse(BaseModel):
    """Contact form response schema"""
    id: int
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    message: Optional[str] = None
    
    class Config:
        from_attributes = True


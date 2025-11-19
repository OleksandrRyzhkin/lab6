from sqlalchemy import Column, Integer, String

from app.core.database import Base


class ContactInfo(Base):
    """Contact information model"""
    __tablename__ = "contact_info"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), nullable=True)
    phone = Column(String(255), nullable=True)
    facebook = Column(String(255), nullable=True)
    whatsapp = Column(String(255), nullable=True)
    cart_link = Column(String(512), nullable=True)
    address = Column(String(255), nullable=True)
    reviews_link = Column(String(255), nullable=True)


class ContactForm(Base):
    """Contact form submission model"""
    __tablename__ = "contact_form"
    
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    address = Column(String(255), nullable=True)
    phone = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True)
    message = Column(String(255), nullable=True)


class EmailRecipients(Base):
    """Email recipients model"""
    __tablename__ = "email_recipients"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), nullable=False)


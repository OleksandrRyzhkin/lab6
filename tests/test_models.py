"""
Tests for database models
"""
from datetime import datetime
from app.models import ContactInfo, ContactForm, EmailRecipients, GalleryPhoto


def test_contact_info_model(db_session):
    """Test ContactInfo model creation"""
    contact = ContactInfo(
        email="test@example.com",
        phone="+380123456789",
        address="Test Address"
    )
    db_session.add(contact)
    db_session.commit()
    db_session.refresh(contact)
    
    assert contact.id is not None
    assert contact.email == "test@example.com"
    assert contact.phone == "+380123456789"


def test_contact_form_model(db_session):
    """Test ContactForm model creation"""
    form = ContactForm(
        first_name="John",
        last_name="Doe",
        email="john@example.com",
        phone="+380123456789",
        message="Test message"
    )
    db_session.add(form)
    db_session.commit()
    db_session.refresh(form)
    
    assert form.id is not None
    assert form.first_name == "John"
    assert form.last_name == "Doe"
    assert form.email == "john@example.com"


def test_email_recipients_model(db_session):
    """Test EmailRecipients model creation"""
    recipient = EmailRecipients(email="recipient@example.com")
    db_session.add(recipient)
    db_session.commit()
    db_session.refresh(recipient)
    
    assert recipient.id is not None
    assert recipient.email == "recipient@example.com"


def test_gallery_photo_model(db_session):
    """Test GalleryPhoto model creation"""
    photo = GalleryPhoto(
        photo="/media/test.jpg",
        meta_title="Test",
        meta_description="Description",
        alt="Alt text",
        is_active=True
    )
    db_session.add(photo)
    db_session.commit()
    db_session.refresh(photo)
    
    assert photo.id is not None
    assert photo.photo == "/media/test.jpg"
    assert photo.is_active is True
    assert photo.created_at is not None
    assert isinstance(photo.created_at, datetime)






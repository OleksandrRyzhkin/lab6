from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.contact import ContactInfo, ContactForm, EmailRecipients
from app.schemas.contact import ContactInfoResponse, ContactFormCreate, ContactFormResponse
from app.services.email_service import EmailService

router = APIRouter()


@router.get(
    "/contact-info",
    response_model=ContactInfoResponse,
    summary="Get contact info",
    description="Get contact information",
    tags=["Contact"]
)
async def get_contact_info(db: Session = Depends(get_db)):
    """Get contact information"""
    contact_info = db.query(ContactInfo).first()
    if not contact_info:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact info not found"
        )
    return contact_info


@router.post(
    "/contact-form",
    response_model=ContactFormResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit contact form",
    description="Submit a contact form",
    tags=["Contact"]
)
async def create_contact_form(
    form_data: ContactFormCreate,
    db: Session = Depends(get_db)
):
    """Create a new contact form submission"""
    try:
        # Create contact form
        contact_form = ContactForm(
            first_name=form_data.first_name,
            last_name=form_data.last_name,
            address=form_data.address,
            phone=form_data.phone,
            email=form_data.email,
            message=form_data.message
        )
        db.add(contact_form)
        db.commit()
        db.refresh(contact_form)
        
        # Get email recipients
        recipients = db.query(EmailRecipients).all()
        recipient_emails = [r.email for r in recipients]
        
        # Send email
        if recipient_emails:
            name = f"{contact_form.first_name or ''} {contact_form.last_name or ''}".strip()
            message = f"""New contact form:
Name: {name}
Phone: {contact_form.phone or 'N/A'}
Email: {contact_form.email or 'N/A'}
Address: {contact_form.address or 'N/A'}
Message: {contact_form.message or 'N/A'}"""
            
            EmailService.send_email(
                subject="New contact form",
                message=message,
                recipients=recipient_emails
            )
        
        return contact_form
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


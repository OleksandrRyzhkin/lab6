"""
Tests for contact endpoints
"""
from app.models import ContactForm


def test_get_contact_info_success(client, sample_contact_info):
    """Test getting contact info successfully"""
    response = client.get("/api/contact-info")
    
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["phone"] == "+380123456789"
    assert data["address"] == "Test Address"
    assert "id" in data


def test_get_contact_info_not_found(client):
    """Test getting contact info when none exists"""
    response = client.get("/api/contact-info")
    
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_create_contact_form_success(client, db_session, sample_email_recipient):
    """Test creating contact form successfully"""
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "phone": "+380123456789",
        "email": "john@example.com",
        "address": "Test Address",
        "message": "Test message"
    }
    
    response = client.post("/api/contact-form", json=form_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["first_name"] == "John"
    assert data["last_name"] == "Doe"
    assert data["phone"] == "+380123456789"
    assert data["email"] == "john@example.com"
    assert "id" in data
    
    # Verify it was saved to database
    contact_form = db_session.query(ContactForm).filter(
        ContactForm.id == data["id"]
    ).first()
    assert contact_form is not None
    assert contact_form.first_name == "John"


def test_create_contact_form_minimal_data(client, db_session):
    """Test creating contact form with minimal data"""
    form_data = {
        "email": "test@example.com"
    }
    
    response = client.post("/api/contact-form", json=form_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_create_contact_form_empty(client):
    """Test creating contact form with empty data"""
    response = client.post("/api/contact-form", json={})
    
    assert response.status_code == 201
    data = response.json()
    assert "id" in data


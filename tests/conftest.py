"""
Pytest configuration and fixtures
"""
import pytest
import os
import tempfile
from sqlalchemy import create_engine, delete
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.core.database import Base, get_db
from app.main import app
from app.models import ContactInfo, ContactForm, EmailRecipients, GalleryPhoto


# Create a temporary file for test database
_test_db_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
_test_db_path = _test_db_file.name
_test_db_file.close()

# Test database URL (file-based SQLite for better compatibility)
TEST_DATABASE_URL = f"sqlite:///{_test_db_path}"

# Create test engine
test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

# Create tables once
Base.metadata.create_all(bind=test_engine)


@pytest.fixture(scope="function")
def db_session():
    """Create a fresh database session for each test"""
    # Create session
    session = TestSessionLocal()
    try:
        # Clear all data before each test
        session.execute(delete(ContactInfo))
        session.execute(delete(ContactForm))
        session.execute(delete(EmailRecipients))
        session.execute(delete(GalleryPhoto))
        session.commit()
        yield session
        # Rollback any uncommitted changes
        session.rollback()
    finally:
        session.close()


def pytest_sessionfinish(session, exitstatus):
    """Clean up test database file after all tests"""
    try:
        if os.path.exists(_test_db_path):
            os.unlink(_test_db_path)
    except Exception:
        pass


@pytest.fixture(scope="function")
def client(db_session):
    """Create a test client with database override"""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()


@pytest.fixture
def sample_contact_info(db_session):
    """Create sample contact info"""
    contact = ContactInfo(
        email="test@example.com",
        phone="+380123456789",
        address="Test Address",
        facebook="https://facebook.com/test",
        whatsapp="https://wa.me/1234567890",
        cart_link="https://cart.example.com",
        reviews_link="https://reviews.example.com"
    )
    db_session.add(contact)
    db_session.commit()
    db_session.refresh(contact)
    return contact


@pytest.fixture
def sample_email_recipient(db_session):
    """Create sample email recipient"""
    recipient = EmailRecipients(email="recipient@example.com")
    db_session.add(recipient)
    db_session.commit()
    db_session.refresh(recipient)
    return recipient


@pytest.fixture
def sample_gallery_photo(db_session):
    """Create sample gallery photo"""
    photo = GalleryPhoto(
        photo="/media/test.jpg",
        meta_title="Test Photo",
        meta_description="Test Description",
        alt="Test Alt",
        is_active=True
    )
    db_session.add(photo)
    db_session.commit()
    db_session.refresh(photo)
    return photo


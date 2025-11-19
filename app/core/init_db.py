"""
Script to initialize the database
Run this to create all tables in a fresh database
"""
from app.core.database import Base, engine


def init_database():
    """Initialize database by creating all tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully!")
    print("\nTables created:")
    print("  - contact_info")
    print("  - contact_form")
    print("  - email_recipients")
    print("  - gallery_photo")


if __name__ == "__main__":
    init_database()


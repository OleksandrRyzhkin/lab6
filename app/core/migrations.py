"""
Database migration script to convert Django SQLite database to SQLAlchemy format
Run this once to migrate existing data if needed
"""
from app.core.database import Base, engine


def migrate_database():
    """Migrate database schema"""
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    migrate_database()


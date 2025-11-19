"""
Tests for gallery endpoints
"""
from app.models import GalleryPhoto


def test_get_gallery_photos_success(client, sample_gallery_photo):
    """Test getting gallery photos successfully"""
    response = client.get("/api/gallery-photo")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["photo"] == "/media/test.jpg"
    assert data[0]["meta_title"] == "Test Photo"
    assert data[0]["is_active"] is True
    assert "id" in data[0]


def test_get_gallery_photos_only_active(client, db_session):
    """Test getting only active gallery photos"""
    # Create active photo
    active_photo = GalleryPhoto(
        photo="/media/active.jpg",
        is_active=True
    )
    db_session.add(active_photo)
    
    # Create inactive photo
    inactive_photo = GalleryPhoto(
        photo="/media/inactive.jpg",
        is_active=False
    )
    db_session.add(inactive_photo)
    db_session.commit()
    
    response = client.get("/api/gallery-photo")
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["is_active"] is True
    assert data[0]["photo"] == "/media/active.jpg"


def test_get_gallery_photos_not_found(client):
    """Test getting gallery photos when none exist"""
    response = client.get("/api/gallery-photo")
    
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_get_gallery_photos_empty_when_all_inactive(client, db_session):
    """Test getting gallery photos when all are inactive"""
    inactive_photo = GalleryPhoto(
        photo="/media/inactive.jpg",
        is_active=False
    )
    db_session.add(inactive_photo)
    db_session.commit()
    
    response = client.get("/api/gallery-photo")
    
    assert response.status_code == 404


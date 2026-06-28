import pytest
from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


def test_read_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to FastAPI CI/CD App!"


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_item():
    """Test creating an item"""
    payload = {
        "name": "Test Item",
        "description": "A test item",
        "price": 29.99
    }
    response = client.post("/items", json=payload)
    assert response.status_code == 200
    assert response.json()["name"] == "Test Item"
    assert response.json()["price"] == 29.99


def test_get_item():
    """Test getting an item"""
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
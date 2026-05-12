import pytest
from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to ML API"


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict():
    """Test prediction endpoint"""
    request_data = {"features": [1.0, 2.0, 3.0, 4.0]}
    response = client.post("/predict", json=request_data)
    
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "confidence" in data
    assert isinstance(data["prediction"], float)
    assert isinstance(data["confidence"], float)
    assert 0 <= data["confidence"] <= 1


def test_predict_single_feature():
    """Test prediction with single feature"""
    request_data = {"features": [5.0]}
    response = client.post("/predict", json=request_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["prediction"] == 5.0

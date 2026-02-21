"""
API Tests — Test the analysis API endpoints.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "Enterprise Intelligence Engine"


def test_analyze_company():
    """Test starting a company analysis."""
    response = client.post("/api/analyze-company", json={
        "domain": "example.com",
        "services": ["AI/ML", "Cloud Migration"],
    })
    assert response.status_code == 200
    data = response.json()
    assert "analysis_id" in data
    assert data["status"] == "processing"


def test_analyze_company_minimal():
    """Test analysis with minimal input."""
    response = client.post("/api/analyze-company", json={
        "domain": "test.com",
    })
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "processing"


def test_get_analysis_not_found():
    """Test retrieving a non-existent analysis."""
    response = client.get("/api/analysis/nonexistent-id")
    assert response.status_code == 404

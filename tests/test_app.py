
from app.app import app

def test_home_page():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Employee Management Application" in response.data

def test_health_check():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert b"healthy" in response.data

def test_employees():
    response = app.test_client().get("/employees")
    assert response.status_code == 200
    assert len(response.json) == 3


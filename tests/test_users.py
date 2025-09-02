from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_user():
    response = client.post("/users/", json={"username": "test", "password": "123"})
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "test"

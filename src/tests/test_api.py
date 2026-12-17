#pip install pytest httpx
#python -m pytest
from fastapi.testclient import TestClient
from src.main import app
client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_chat_validation():
    response = client.post(
            "/chat",json={
                "session_id": "test_user",
                "message": ""
                        })
    assert response.status_code == 422


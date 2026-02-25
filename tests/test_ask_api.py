from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ask_returns_answer():
    response = client.post("/ask", json={"question": "What is termination clause?"})
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert isinstance(data["answer"], str)
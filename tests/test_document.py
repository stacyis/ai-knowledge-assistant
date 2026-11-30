from uuid import UUID

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_document_right():
    response = client.post("/documents", 
                           json={"name": "Теория автоматического управления", "content": "Грустная книжка"})
    assert response.status_code == 201
    data = response.json()
    assert 'id' in data
    assert UUID(data["id"]).version == 4
    assert data["name"] == "Теория автоматического управления"
    assert data["content"] == "Грустная книжка"

def test_create_document_false():
    response = client.post("/documents", json={"content": "Грустная книжка"})
    assert response.status_code == 422
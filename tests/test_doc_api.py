from fastapi.testclient import TestClient
from app.repositories import DocumentRepository
from app.main import app
from uuid import UUID

def test_create_and_get_document(client: TestClient, document_repository: DocumentRepository) -> None:
    response = client.post("/documents", 
                           json = {"name":"Ну и фигня",
                                   "content":"Я ничего не понимаю"})
    assert response.status_code == 201
    listing = client.get("/documents")
    assert listing.status_code == 200
    assert listing.json() == [response.json()]
    assert len(document_repository.get_all()) == 1
    assert (str(document_repository.get_all()[0].id) == response.json()["id"])

def test_empty_documents(client: TestClient) -> None:
    resp = client.get("/documents")   

    assert resp.status_code == 200
    assert resp.json() == []

def test_create_multiple_documents(client: TestClient, document_repository: DocumentRepository) -> None:
    resp = client.post("/documents", 
                           json = {"name":"Тест на мультики",
                                   "content":"Я первый документ я такой крейзи"})
    assert resp.status_code == 201
    data1 = resp.json()
    resp = client.post("/documents", 
                           json = {"name":"Т222",
                                   "content":"Я второй док я не крутой"})
    assert resp.status_code == 201
    data2 = resp.json()
    assert data1["id"] != data2["id"]
    assert data1["name"] == "Тест на мультики"
    assert data2["content"] == "Я второй док я не крутой"

    listing = client.get("/documents")
    assert len(document_repository.get_all()) == 2
    assert (str(document_repository.get_all()[0].id) == data1["id"])
    assert (str(document_repository.get_all()[1].id) == data2["id"])
    

def test_repository_override(client: TestClient, document_repository: DocumentRepository) -> None:
    resp = client.post("/documents", json = {"name": "Инструкция", "content": "Выключить стенд"})
    assert resp.status_code == 201

    doc_id = UUID(resp.json()["id"])
    saved_doc = document_repository.get_by_id(doc_id) 

    assert saved_doc is not None
    assert saved_doc.name == "Инструкция"
    assert saved_doc.content == "Выключить стенд"
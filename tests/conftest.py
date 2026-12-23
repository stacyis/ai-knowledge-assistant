import pytest
from collections.abc import Iterator
from fastapi.testclient import TestClient
from uuid import uuid4
from app.models import Document, DocumentChunk, DocumentResponse
from app.repositories import DocumentRepository
from collections.abc import Callable
from app.main import app
from app.dependencies import get_document_repository

@pytest.fixture(scope="function")
def document_repository() -> DocumentRepository:
    return DocumentRepository()

@pytest.fixture(scope="function")
def sample_document() -> DocumentResponse:
    return DocumentResponse(
        name="TAU",
        content="Теория автоматического управления"
    )

@pytest.fixture(scope="function")
def sample_chunk() -> DocumentChunk:
    return DocumentChunk(document_id=uuid4(),
                         text=",kf,kf,kf,kf",
                         chunk_index=7,
                         page_number=2)


@pytest.fixture
def result_factory() -> Callable[[str, str], DocumentResponse]:
    def create_result(name: str, text: str) -> DocumentResponse:
        return DocumentResponse(name=name, content=text)
    
    return create_result

@pytest.fixture
def factory_chunk() -> Callable[[str, int, int, list[float]], DocumentChunk]:
    def create_result(text: str, chunk_index: int, page_number: int, embedding: list[float]) -> DocumentChunk:
        return DocumentChunk(document_id=uuid4(),text=text, chunk_index=chunk_index, id = uuid4(), page_number=page_number, embedding=embedding)
    
    return create_result

@pytest.fixture
def client(document_repository: DocumentRepository) -> Iterator[TestClient]:

    def override_repository() -> DocumentRepository:
        return document_repository

    app.dependency_overrides[get_document_repository] = override_repository

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.pop(
            get_document_repository,
            None
        )

@pytest.fixture(scope="function")
def array_chunks() -> list[DocumentChunk]:
    chunks = [
        DocumentChunk(document_id=uuid4(), text="Восстановление связи с контроллером после сбоя", chunk_index=1, embedding=[0.9, 0.4, 0, 0]),
        DocumentChunk(document_id=uuid4(), text="Диагностика сетевого подключения управляющего блока", chunk_index=1, embedding=[0.6, 0.8, 0, 0]),
        DocumentChunk(document_id=uuid4(), text="Контроль заряда аккумуляторной батареи", chunk_index=1, embedding=[0.1, 0.1, 0.9, 0.3]),
        DocumentChunk(document_id=uuid4(), text="Настройка механической нагрузки двигателя", chunk_index=1, embedding=[0.2, 0.1, 0.8, 0.5]),
        DocumentChunk(document_id=uuid4(), text="Общие сведения об оборудовании", chunk_index=1, embedding=[0.5, 0.5, 0.5, 0.5]),
        DocumentChunk(document_id=uuid4(), text="Неиндексированная запись", chunk_index=1, embedding=[])]

    return chunks
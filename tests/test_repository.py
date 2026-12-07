from uuid import uuid4
from app.models import Document, DocumentChunk, DocumentResponse
from app.repositories import DocumentRepository


def test_empty_repository(document_repository: DocumentRepository) -> None:
    assert document_repository.get_all() == []

def test_add_document(document_repository: DocumentRepository, sample_document: DocumentResponse) -> None:
    document_repository.add(sample_document)
    assert document_repository.get_all() == [sample_document]


def test_get_result_by_id(
    document_repository: DocumentRepository,
    sample_document: DocumentResponse) -> None:
    document_repository.add(sample_document)
    result = document_repository.get_by_id(sample_document.id)
    assert result == sample_document


def test_get_nonexistent_result(document_repository: DocumentRepository) -> None:

    result = document_repository.get_by_id(uuid4())
    assert result is None
    
def test_multiple_results(document_repository, result_factory) -> None:

    first = result_factory("Book 1", "3000.0")
    second = result_factory("Book 2", "4000.0")

    document_repository.add(first)
    document_repository.add(second)

    assert len(document_repository.get_all()) == 2
    assert document_repository.get_by_id(first.id) == first
    assert document_repository.get_by_id(second.id) == second
    assert first.id != second.id
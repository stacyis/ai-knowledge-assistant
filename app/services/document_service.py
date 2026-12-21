from app.models import Document, DocumentResponse
from uuid import uuid4
from app.repositories import DocumentRepository

class DocumentService:
    def __init__(self, repository: DocumentRepository) -> None:
        self._repository = repository

    def create_document(self, request: Document) -> DocumentResponse:
        document = DocumentResponse(
            name=request.name,
            content=request.content)
        self._repository.add(document)
        return document

    def list_documents(self) -> list[DocumentResponse]:
        return self._repository.get_all()


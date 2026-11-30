from app.Models import Document, DocumentResponse
from uuid import uuid4
from app.repositories import DocumentRepository

def create_document(
        request: Document, 
        history: DocumentRepository) -> DocumentResponse:
    document = DocumentResponse(
        name=request.name,
        content=request.content)
    history.add(document)
    return document

def list_documents(history: DocumentRepository) -> list[DocumentResponse]:
    return history.get_all()


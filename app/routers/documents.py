from fastapi import APIRouter
from app.services import document_service
from app.repositories import DocumentRepository
from app.models import Document, DocumentResponse

history = DocumentRepository()
router = APIRouter(prefix = "/documents", tags = ["Documents"])

@router.get("", response_model=list[DocumentResponse])
def get_documents():
    return document_service.list_documents(history)

@router.post("", status_code=201, response_model=DocumentResponse)
def post_documents(request: Document):
    return document_service.create_document(request, history)
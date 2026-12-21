from app.repositories import DocumentRepository
from app.services import DocumentService
from fastapi import Depends
from typing import Annotated

repository = DocumentRepository()

def get_document_repository() -> DocumentRepository:
    return repository

def get_document_service(repo: Annotated[DocumentRepository, 
    Depends(get_document_repository)]) -> DocumentService: # type: ignore
        return DocumentService(repo)

MotorServiceDep = Annotated[
    DocumentService,
    Depends(get_document_service)
]
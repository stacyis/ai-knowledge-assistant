from fastapi import APIRouter
from app.dependencies import MotorServiceDep
from app.models import Document, DocumentResponse

router = APIRouter(prefix = "/documents", tags = ["Documents"])


@router.get("", response_model=list[DocumentResponse])
def get_documents(service: MotorServiceDep) -> list[DocumentResponse]: # type: ignore
    return service.list_documents()

@router.post("", status_code=201, response_model=DocumentResponse)
def post_documents(request: Document, service: MotorServiceDep) -> DocumentResponse: # type: ignore
    return service.create_document(request)
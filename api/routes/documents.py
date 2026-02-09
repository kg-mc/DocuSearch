from fastapi import APIRouter
from api.schemas.document import DocumentCreate
from core.services.document_service import document_service
router = APIRouter()


@router.post("/documents/", tags=["Documentos"])
async def post_documents(Document: DocumentCreate):
    return document_service(title=Document.title, content=Document.content)
from fastapi import APIRouter, File, UploadFile

from app.services.document_service import process_document

router = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    return await process_document(file)
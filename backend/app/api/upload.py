from fastapi import APIRouter, File, UploadFile

from app.services.file_service import save_file

router = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    saved_path = await save_file(file)

    return {
        "filename": file.filename,
        "saved_to": str(saved_path),
    }
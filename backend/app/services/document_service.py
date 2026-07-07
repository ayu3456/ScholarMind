from fastapi import UploadFile

from app.services.embedding_service import generate_embeddings
from app.services.file_service import save_file
from app.services.langchain_chunk_service import chunk_text
from app.services.pdf_service import extract_text

from app.repositories.vector_repository import store
async def process_document(file: UploadFile):
    saved_path = await save_file(file)

    text = extract_text(str(saved_path))

    chunks = chunk_text(text)

    embeddings = generate_embeddings(chunks)

    store(
    chunks,
    embeddings,
)
    return {
        "filename": file.filename,
        "characters": len(text),
        "chunks": len(chunks),
        "embeddings": len(embeddings),
    }
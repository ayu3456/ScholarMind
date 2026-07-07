from fastapi import FastAPI

from app.api.upload import router as upload_router

app = FastAPI(
    title="DeepScholar API",
    description="AI-powered Research Assistant",
    version="1.0.0",
)

app.include_router(upload_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to DeepScholar 🚀",
        "version": "1.0.0",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }
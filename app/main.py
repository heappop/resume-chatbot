from fastapi import FastAPI

from app.core.database import Base, engine
from app.api.auth import router as auth_router
from app.api.rag import router as rag_router


# IMPORTANT
from app.models.user import User

app = FastAPI(
    title="Resume RAG Chatbot",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(rag_router)



@app.get("/health")
def health():
    return {
        "status": "running"
    }
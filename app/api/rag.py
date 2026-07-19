from pathlib import Path
from typing import List

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.rag_service import RAGService

router = APIRouter(prefix="/rag", tags=["RAG"])
rag_service = RAGService()


@router.post("/upload", status_code=status.HTTP_200_OK)
async def upload_document(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file")

    save_path = Path("uploads") / file.filename
    with save_path.open("wb") as buffer:
        content = await file.read()
        buffer.write(content)

    success, message = rag_service.add_document(str(save_path))
    if not success:
        raise HTTPException(status_code=400, detail=message)

    return {"message": message, "file": file.filename}


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    answer, sources = rag_service.answer(request.question)
    return ChatResponse(answer=answer, sources=sources)

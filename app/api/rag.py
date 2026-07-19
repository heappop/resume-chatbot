"""
Resume RAG APIs

This module contains all APIs related to

- Resume Upload
- Resume Indexing
- Resume Chat

Author: Ankit Kumar Pathak
"""

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends,
    HTTPException,
    status,
)

from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User

from app.services.rag_service import RAGService

router = APIRouter(
    prefix="/resume",
    tags=["Resume RAG"],
)

@router.post(
    "/upload",
    status_code=status.HTTP_201_CREATED,
)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Upload Resume

    Accepts PDF

    Saves PDF

    Creates Embeddings

    Stores vectors in Pinecone
    """

    return await RAGService.upload_resume(
        file=file,
        db=db,
        current_user=current_user,
    )
"""
RAG Service

This service contains all business logic related to

1. Resume Upload
2. Resume Indexing
3. Resume Chat

Author: Ankit Kumar Pathak
"""

import os
import uuid
import aiofiles

from fastapi import (
    UploadFile,
    HTTPException,
    status,
)

from sqlalchemy.orm import Session

from app.models.user import User
from app.core.config import settings


class RAGService:

    @staticmethod
    async def upload_resume(
        file: UploadFile,
        db: Session,
        current_user: User,
    ):
        """
        Upload Resume

        Flow

        1. Validate PDF
        2. Validate File Size
        3. Create Upload Folder
        4. Generate Unique Filename
        5. Save File
        6. Return Success
        """

        # -----------------------------
        # Validate File Extension
        # -----------------------------

        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only PDF files are allowed."
            )

       

        # -----------------------------
        # Read File
        # -----------------------------

        contents = await file.read()

        # -----------------------------
        # Validate File Size
        # -----------------------------

        file_size = len(contents)

        if file_size > settings.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File size exceeds maximum limit."
            )

        # -----------------------------
        # Create Upload Folder
        # -----------------------------

        os.makedirs(
            settings.UPLOAD_DIR,
            exist_ok=True,
        )

        # -----------------------------
        # Generate Unique Filename
        # -----------------------------

        filename = f"{uuid.uuid4()}.pdf"

        file_path = os.path.join(
            settings.UPLOAD_DIR,
            filename,
        )

        # -----------------------------
        # Save PDF
        # -----------------------------

        async with aiofiles.open(
            file_path,
            "wb",
        ) as out_file:

            await out_file.write(contents)

        # -----------------------------
        # TODO
        # Index Resume
        # -----------------------------

        return {
            "success": True,
            "message": "Resume uploaded successfully.",
            "filename": filename,
            "path": file_path,
            "uploaded_by": current_user.id,
        }
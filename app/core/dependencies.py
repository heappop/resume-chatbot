"""
FastAPI Dependencies

Contains reusable dependencies:

1. Database session dependency
2. Current authenticated user dependency

Author: Ankit Kumar Pathak
"""


from typing import Generator

from fastapi import (
    Depends,
    HTTPException,
    Security,
    status,
)

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_access_token

from app.models.user import User
from app.repositories.user_repository import UserRepository



# -------------------------------------------------
# JWT Bearer Authentication
# -------------------------------------------------

security = HTTPBearer()



# -------------------------------------------------
# Database Dependency
# -------------------------------------------------

def get_database() -> Generator[Session, None, None]:
    """
    Provide SQLAlchemy database session.
    """

    yield from get_db()



# -------------------------------------------------
# Current Logged-in User Dependency
# -------------------------------------------------

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(security),
    db: Session = Depends(get_database),
) -> User:
    """
    Validate JWT token and return current user.

    Flow:

    Request
       |
       |
    Authorization Header
       |
       |
    Bearer JWT Token
       |
       |
    Decode JWT
       |
       |
    Extract user id
       |
       |
    Fetch user from DB
       |
       |
    Return User Object
    """


    # Extract JWT token
    token = credentials.credentials


    print(
        "TOKEN RECEIVED:",
        token
    )


    # Decode JWT
    payload = decode_access_token(token)


    print(
        "JWT PAYLOAD:",
        payload
    )


    if not payload:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
        )


    # User id stored in JWT "sub"
    user_id = payload.get("sub")


    if not user_id:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
        )


    # Fetch user from database

    user = UserRepository.get_by_id(
        db=db,
        user_id=int(user_id),
    )


    if not user:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )


    print(
        "AUTHENTICATED USER ID:",
        user.id
    )


    return user
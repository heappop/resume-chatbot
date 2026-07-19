from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db


def get_database() -> Session:
    yield from get_db()
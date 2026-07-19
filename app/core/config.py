"""
Application Configuration

Loads all environment variables from .env
using Pydantic Settings.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # -------------------------------------------------
    # Application
    # -------------------------------------------------
    APP_NAME: str
    APP_VERSION: str
    DEBUG: bool

    HOST: str
    PORT: int

    # -------------------------------------------------
    # MySQL
    # -------------------------------------------------
    MYSQL_HOST: str
    MYSQL_PORT: int
    MYSQL_DATABASE: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str

    # -------------------------------------------------
    # JWT
    # -------------------------------------------------
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # -------------------------------------------------
    # Google Gemini
    # -------------------------------------------------
    GOOGLE_API_KEY: str

    # -------------------------------------------------
    # Pinecone
    # -------------------------------------------------
    PINECONE_API_KEY: str
    PINECONE_INDEX_NAME: str

    # -------------------------------------------------
    # File Upload
    # -------------------------------------------------
    UPLOAD_DIR: str = "uploads"

    # 20 MB
    MAX_FILE_SIZE: int = 20 * 1024 * 1024

    # -------------------------------------------------
    # Pydantic Configuration
    # -------------------------------------------------
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )


settings = Settings()
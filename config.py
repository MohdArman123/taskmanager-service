from pydantic_settings import BaseSettings
from typing import Literal

class Settings(BaseSettings):

    # Environment
    ENVIRONMENT: Literal["local", "localtest", "development", "production"]
    DEBUG: bool

    # Database
    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_USER: str
    DATABASE_PASSWORD: str
    DATABASE_NAME: str
    TEST_DATABASE_NAME: str

    # JWT
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # API
    PROJECT_NAME: str
    PROJECT_VERSION: str
    APP_PORT: int
    CLIENT_ORIGIN: str

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

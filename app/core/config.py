from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    database_url: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    email_host: str
    email_port: int = 587
    email_host_user: str
    email_host_password: str
    email_use_tls: bool = True
    redis_url: str
    environment: str = "development"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
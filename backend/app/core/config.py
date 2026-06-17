from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "DO-ERP Backend"
    api_prefix: str = "/auth"
    secret_key: str = "changeme-please-update"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    database_url: str = "sqlite:///./erp.db"
    allowed_origins: list[str] = ["http://localhost:3000"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()

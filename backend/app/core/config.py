from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "DO-ERP Backend"
    api_prefix: str = "/auth"
    secret_key: str = "changeme-please-update"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    mongodb_uri: str = "mongodb+srv://db_user:Admin123!@erpcluster.zggrz5h.mongodb.net/?retryWrites=true&w=majority&appName=erpCluster"
    mongo_db_name: str = "do_db"
    allowed_origins: list[str] = ["http://localhost:3000"]
    # Password hashing schemes (order matters: first is used for new hashes)
    pwd_hash_schemes: list[str] = ["pbkdf2_sha256", "bcrypt"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()

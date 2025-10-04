from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    api_debug: bool = True
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/keto"
    redis_url: str = "redis://localhost:6379/0"
    jwt_secret: str = "change_me"
    allowed_origins: str = "*"

    class Config:
        env_prefix = ""
        case_sensitive = False

settings = Settings()

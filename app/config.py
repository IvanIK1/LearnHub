
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict 


class Settings(BaseSettings):
    DB_HOST : str
    DB_PORT : int
    DB_NAME : str
    DB_USER : str
    DB_PASSWORD : str
    model_config = SettingsConfigDict(env_file=".env")
    ALLOWED_ORIGINS : list[str] = ["http://localhost:3000"]
    SECRET_KEY : str
    ALGORITHM : str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES : int = 30 
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379


@lru_cache
def get_settings() -> Settings:

  return Settings()
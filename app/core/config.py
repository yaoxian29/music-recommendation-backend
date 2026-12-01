# app/core/config.py
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    PROJECT_NAME: str = "Music API"
    VERSION: str = "1.0.0"
    API_STR: str = "/api"

    # 環境變數讀取資料庫憑證
    DATABASE_USERNAME: str
    DATABASE_PASSWORD: str
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "music_database"

    # 動態構建 DATABASE_URL
    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+pg8000://"
            f"{self.DATABASE_USERNAME}:{self.DATABASE_PASSWORD}@"
            f"{self.DATABASE_HOST}:{self.DATABASE_PORT}/"
            f"{self.DATABASE_NAME}"
        )

    # === Qdrant 向量資料庫相關設定 ===
    VECTOR_DATABASE_URL: str = "http://localhost:6333"
    VECTOR_DATABASE_API_KEY: str | None = None
    COLLECTION_NAME_SONG: str = "song_features"
    COLLECTION_NAME_USER_HISTORY: str = "user_song_vectors"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
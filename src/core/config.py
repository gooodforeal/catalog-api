"""Конфигурация приложения"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения"""

    database_url: str = (
        "postgresql+asyncpg://catalog_user:catalog_password@db:5432/catalog_db"
    )
    project_name: str = "Catalog API"
    project_version: str = "0.1.0"
    debug: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings = Settings()

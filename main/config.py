from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict

Environment = Literal["dev", "production"]

class AppConfig(BaseSettings):
    environment: Environment

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

config = AppConfig()
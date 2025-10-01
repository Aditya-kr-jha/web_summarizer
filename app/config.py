import os

from pydantic_settings import BaseSettings

_CONFIG_DIR = os.path.dirname(os.path.abspath(__file__))


class Settings(BaseSettings):
    OPENAI_API_KEY: str = "rhrytuejifuhru4577838478f47ty748urujruty478uru4t58y"
    OPENAI_MODEL: str = "gpt-5-nano"
    REQUEST_TIMEOUT: float = 30.0

    class Config:
        env_file = os.path.join(_CONFIG_DIR, ".env")
        env_file_encoding = "utf-8"
        case_sensitive = True


settings = Settings()

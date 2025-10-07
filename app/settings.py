from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Email Configuration
    SMTP_SERVER: str = ""
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_USE_TLS: bool = True
    
    # Application Configuration
    PORT: int = 5006
    APP_NAME: str = "Email Service Boilerplate"
    APP_VERSION: str = "1.0.0"
    
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
    }


@lru_cache()
def get_settings() -> Settings:
    """
    Get the application settings.

    :return: An instance of Settings containing the application configuration.
    """
    return Settings()

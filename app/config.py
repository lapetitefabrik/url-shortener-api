"""
URL Shortener API - Configuration settings

Centralized configuration using Pydantic Settings Management.
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    Environment variables:
    - GRIST_API_KEY: API key for Grist
    - GRIST_DOC_ID: Document ID for Grist database
    - GRIST_TABLE_NAME: Table name in Grist (default: 'url_shortener')
    - APP_HOST: Host to run the API (default: '0.0.0.0')
    - APP_PORT: Port to run the API (default: 8000)
    - ENVIRONMENT: Environment name (default: 'development')
    """
    
    # Grist configuration
    GRIST_API_KEY: str
    GRIST_DOC_ID: str
    GRIST_TABLE_NAME: str = "url_shortener"
    
    # Application configuration
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    ENVIRONMENT: str = "development"
    
    # Domain configuration
    SHORT_DOMAIN: str = "links.bs.team"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Create settings instance
settings = Settings()

# Validate required settings
required_settings = ["GRIST_API_KEY", "GRIST_DOC_ID"]
for setting_name in required_settings:
    if not getattr(settings, setting_name):
        raise ValueError(f"Required environment variable {setting_name} is not set")

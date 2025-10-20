"""Configuration management for the backend."""

from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # API Settings
    api_host: str = "127.0.0.1"
    api_port: int = 8765
    debug: bool = False

    # AI Provider API Keys
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    google_api_key: Optional[str] = None

    # Ollama Settings (local)
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama2"

    # LM Studio Settings (local)
    lm_studio_base_url: str = "http://localhost:1234/v1"

    # Security Settings
    max_command_length: int = 1000
    command_timeout: int = 300  # 5 minutes
    enable_command_logging: bool = True
    require_sudo_confirmation: bool = True

    # Dangerous commands that always require confirmation
    dangerous_commands: list[str] = [
        "rm",
        "dd",
        "mkfs",
        "fdisk",
        "parted",
        "systemctl stop",
        "systemctl disable",
        "reboot",
        "shutdown",
        "init",
        "poweroff",
    ]


settings = Settings()

"""Shared message schemas for IPC communication."""

from enum import Enum
from typing import Optional, Any
from datetime import datetime
from pydantic import BaseModel, Field


class MessageRole(str, Enum):
    """Message role in the conversation."""

    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class AIProvider(str, Enum):
    """Supported AI providers."""

    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    OLLAMA = "ollama"
    LM_STUDIO = "lm_studio"


class CommandStatus(str, Enum):
    """Command execution status."""

    PENDING = "pending"
    APPROVED = "approved"
    DENIED = "denied"
    EXECUTING = "executing"
    SUCCESS = "success"
    FAILED = "failed"


class ChatMessage(BaseModel):
    """Chat message model."""

    role: MessageRole
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Optional[dict[str, Any]] = None


class CommandRequest(BaseModel):
    """Request to execute a command."""

    command: str
    description: str
    requires_sudo: bool = False
    is_dangerous: bool = False
    estimated_impact: str = "low"  # low, medium, high


class CommandResponse(BaseModel):
    """Response from command execution."""

    request_id: str
    status: CommandStatus
    stdout: Optional[str] = None
    stderr: Optional[str] = None
    exit_code: Optional[int] = None
    execution_time: Optional[float] = None
    error_message: Optional[str] = None


class TroubleshootRequest(BaseModel):
    """Request to troubleshoot an issue."""

    message: str
    provider: AIProvider = AIProvider.OPENAI
    context: Optional[dict[str, Any]] = None


class TroubleshootResponse(BaseModel):
    """Response from AI troubleshooting."""

    message: str
    suggested_commands: list[CommandRequest] = []
    reasoning: Optional[str] = None
    requires_user_input: bool = False


class SystemInfo(BaseModel):
    """System information."""

    os_name: str
    os_version: str
    kernel_version: str
    hostname: str
    cpu_count: int
    memory_total: int
    memory_available: int
    disk_usage: dict[str, Any]


class ProviderConfig(BaseModel):
    """AI Provider configuration."""

    provider: AIProvider
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    model: Optional[str] = None
    enabled: bool = True

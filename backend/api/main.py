"""Main FastAPI application."""

import logging
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.config import settings
from backend.ai_providers import OpenAIProvider, AnthropicProvider, OllamaProvider
from backend.command_executor import CommandExecutor
from backend.diagnostics import get_system_info, get_system_logs
from shared.schemas import (
    AIProvider,
    TroubleshootRequest,
    TroubleshootResponse,
    CommandRequest,
    CommandResponse,
    SystemInfo,
    ProviderConfig,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global instances
command_executor = CommandExecutor()
ai_providers = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    logger.info("Starting Linux AI Troubleshooter backend...")

    # Initialize AI providers
    if settings.openai_api_key:
        ai_providers[AIProvider.OPENAI] = OpenAIProvider(api_key=settings.openai_api_key)
        logger.info("OpenAI provider initialized")

    if settings.anthropic_api_key:
        ai_providers[AIProvider.ANTHROPIC] = AnthropicProvider(
            api_key=settings.anthropic_api_key
        )
        logger.info("Anthropic provider initialized")

    ai_providers[AIProvider.OLLAMA] = OllamaProvider(
        base_url=settings.ollama_base_url, model=settings.ollama_model
    )
    logger.info("Ollama provider initialized")

    yield

    logger.info("Shutting down...")


app = FastAPI(
    title="Linux AI Troubleshooter API",
    description="AI-powered Linux troubleshooting backend",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Linux AI Troubleshooter API", "version": "0.1.0"}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/system/info", response_model=SystemInfo)
async def system_info():
    """Get system information."""
    return await get_system_info()


@app.get("/system/logs")
async def system_logs(lines: int = 50):
    """Get recent system logs."""
    logs = await get_system_logs(lines)
    return {"logs": logs}


@app.get("/providers")
async def list_providers():
    """List available AI providers and their status."""
    providers = []

    for provider_name, provider in ai_providers.items():
        is_available = await provider.is_available()
        providers.append(
            {
                "name": provider_name,
                "available": is_available,
                "model": provider.model,
            }
        )

    return {"providers": providers}


@app.post("/chat", response_model=TroubleshootResponse)
async def chat(request: TroubleshootRequest):
    """Process a troubleshooting request.

    Args:
        request: Troubleshoot request with user message

    Returns:
        AI response with suggestions
    """
    provider = ai_providers.get(request.provider)

    if not provider:
        raise HTTPException(status_code=400, detail=f"Provider {request.provider} not available")

    if not await provider.is_available():
        raise HTTPException(
            status_code=503, detail=f"Provider {request.provider} is not available"
        )

    # Convert request to messages
    from shared.schemas import ChatMessage, MessageRole

    messages = [ChatMessage(role=MessageRole.USER, content=request.message)]

    try:
        response = await provider.chat(messages)
        return response
    except Exception as e:
        logger.error(f"Error in chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/command/request")
async def request_command(request: CommandRequest):
    """Request to execute a command.

    Args:
        request: Command request

    Returns:
        Request ID for tracking
    """
    request_id = await command_executor.request_command(request)
    return {"request_id": request_id, "command": request}


@app.post("/command/execute/{request_id}", response_model=CommandResponse)
async def execute_command(request_id: str, approved: bool = True):
    """Execute a previously requested command.

    Args:
        request_id: ID of the command request
        approved: Whether the user approved the command

    Returns:
        Command execution results
    """
    response = await command_executor.execute_command(request_id, approved)
    return response


@app.get("/command/{request_id}")
async def get_command(request_id: str):
    """Get a pending command by ID.

    Args:
        request_id: Request ID

    Returns:
        Command request if found
    """
    command = command_executor.get_pending_command(request_id)
    if not command:
        raise HTTPException(status_code=404, detail="Command not found")
    return command


@app.delete("/command/{request_id}")
async def cancel_command(request_id: str):
    """Cancel a pending command.

    Args:
        request_id: Request ID

    Returns:
        Success status
    """
    success = command_executor.cancel_command(request_id)
    if not success:
        raise HTTPException(status_code=404, detail="Command not found")
    return {"message": "Command cancelled"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=settings.api_host, port=settings.api_port, log_level="info")

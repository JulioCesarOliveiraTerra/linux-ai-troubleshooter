"""Ollama local provider implementation."""

import json
from typing import Optional
import httpx
from shared.schemas import ChatMessage, TroubleshootResponse, CommandRequest, MessageRole
from .base import BaseAIProvider


class OllamaProvider(BaseAIProvider):
    """Ollama local AI provider."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
    ):
        """Initialize Ollama provider.

        Args:
            api_key: Not used for Ollama
            base_url: Ollama server URL (default: http://localhost:11434)
            model: Model to use (default: llama2)
        """
        super().__init__(api_key, base_url, model)
        self.base_url = base_url or "http://localhost:11434"
        self.model = model or "llama2"

    async def chat(
        self,
        messages: list[ChatMessage],
        system_prompt: Optional[str] = None,
    ) -> TroubleshootResponse:
        """Send a chat request to Ollama.

        Args:
            messages: List of chat messages
            system_prompt: Optional system prompt

        Returns:
            TroubleshootResponse with AI's response
        """
        ollama_messages = []

        for msg in messages:
            ollama_messages.append({"role": msg.role.value, "content": msg.content})

        prompt_with_instruction = (
            system_prompt or self._build_system_prompt()
        ) + "\n\nIMPORTANT: Respond ONLY with valid JSON, no additional text."

        payload = {
            "model": self.model,
            "messages": ollama_messages,
            "system": prompt_with_instruction,
            "stream": False,
            "format": "json",
        }

        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(f"{self.base_url}/api/chat", json=payload)
                response.raise_for_status()

                data = response.json()
                content = data.get("message", {}).get("content", "")

                try:
                    parsed = json.loads(content)
                except json.JSONDecodeError:
                    return TroubleshootResponse(
                        message=content,
                        suggested_commands=[],
                        reasoning="Response was not in expected JSON format",
                    )

                suggested_commands = [
                    CommandRequest(**cmd) for cmd in parsed.get("suggested_commands", [])
                ]

                return TroubleshootResponse(
                    message=parsed.get("message", ""),
                    suggested_commands=suggested_commands,
                    reasoning=parsed.get("reasoning"),
                    requires_user_input=parsed.get("requires_user_input", False),
                )

        except Exception as e:
            return TroubleshootResponse(
                message=f"Error communicating with Ollama: {str(e)}",
                suggested_commands=[],
            )

    async def is_available(self) -> bool:
        """Check if Ollama is available.

        Returns:
            True if Ollama server is reachable
        """
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{self.base_url}/api/tags")
                return response.status_code == 200
        except Exception:
            return False

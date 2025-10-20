"""Anthropic Claude provider implementation."""

import json
from typing import Optional
from anthropic import AsyncAnthropic
from shared.schemas import ChatMessage, TroubleshootResponse, CommandRequest, MessageRole
from .base import BaseAIProvider


class AnthropicProvider(BaseAIProvider):
    """Anthropic Claude API provider."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
    ):
        """Initialize Anthropic provider.

        Args:
            api_key: Anthropic API key
            base_url: Optional base URL
            model: Model to use (default: claude-3-5-sonnet-20241022)
        """
        super().__init__(api_key, base_url, model)
        self.model = model or "claude-3-5-sonnet-20241022"
        self.client = AsyncAnthropic(api_key=api_key)

    async def chat(
        self,
        messages: list[ChatMessage],
        system_prompt: Optional[str] = None,
    ) -> TroubleshootResponse:
        """Send a chat request to Anthropic Claude.

        Args:
            messages: List of chat messages
            system_prompt: Optional system prompt

        Returns:
            TroubleshootResponse with AI's response
        """
        claude_messages = []

        for msg in messages:
            if msg.role != MessageRole.SYSTEM:
                claude_messages.append({"role": msg.role.value, "content": msg.content})

        system = system_prompt or self._build_system_prompt()

        try:
            response = await self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                system=system,
                messages=claude_messages,
                temperature=0.7,
            )

            content = response.content[0].text

            # Try to parse as JSON
            try:
                parsed = json.loads(content)
            except json.JSONDecodeError:
                # If not JSON, treat as plain text response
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
                message=f"Error communicating with Anthropic: {str(e)}",
                suggested_commands=[],
            )

    async def is_available(self) -> bool:
        """Check if Anthropic is available.

        Returns:
            True if API key is set
        """
        return bool(self.api_key)

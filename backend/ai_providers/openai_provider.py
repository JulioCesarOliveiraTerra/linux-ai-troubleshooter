"""OpenAI provider implementation."""

import json
from typing import Optional
from openai import AsyncOpenAI
from shared.schemas import ChatMessage, TroubleshootResponse, CommandRequest, MessageRole
from .base import BaseAIProvider


class OpenAIProvider(BaseAIProvider):
    """OpenAI API provider."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
    ):
        """Initialize OpenAI provider.

        Args:
            api_key: OpenAI API key
            base_url: Optional base URL (for compatible APIs)
            model: Model to use (default: gpt-4-turbo-preview)
        """
        super().__init__(api_key, base_url, model)
        self.model = model or "gpt-4-turbo-preview"
        self.client = AsyncOpenAI(api_key=api_key, base_url=base_url)

    async def chat(
        self,
        messages: list[ChatMessage],
        system_prompt: Optional[str] = None,
    ) -> TroubleshootResponse:
        """Send a chat request to OpenAI.

        Args:
            messages: List of chat messages
            system_prompt: Optional system prompt

        Returns:
            TroubleshootResponse with AI's response
        """
        openai_messages = []

        if system_prompt:
            openai_messages.append({"role": "system", "content": system_prompt})
        else:
            openai_messages.append({"role": "system", "content": self._build_system_prompt()})

        for msg in messages:
            openai_messages.append({"role": msg.role.value, "content": msg.content})

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=openai_messages,
                temperature=0.7,
                response_format={"type": "json_object"},
            )

            content = response.choices[0].message.content
            if not content:
                return TroubleshootResponse(
                    message="No response from AI",
                    suggested_commands=[],
                )

            parsed = json.loads(content)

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
                message=f"Error communicating with OpenAI: {str(e)}",
                suggested_commands=[],
            )

    async def is_available(self) -> bool:
        """Check if OpenAI is available.

        Returns:
            True if API key is set and client is configured
        """
        if not self.api_key:
            return False

        try:
            # Try a simple API call to verify connectivity
            await self.client.models.list()
            return True
        except Exception:
            return False

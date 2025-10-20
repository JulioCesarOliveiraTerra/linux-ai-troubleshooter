"""Base interface for AI providers."""

from abc import ABC, abstractmethod
from typing import Optional
from shared.schemas import ChatMessage, TroubleshootResponse


class BaseAIProvider(ABC):
    """Base class for all AI providers."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
    ):
        """Initialize the AI provider.

        Args:
            api_key: API key for the provider
            base_url: Base URL for the API (for local models)
            model: Model name to use
        """
        self.api_key = api_key
        self.base_url = base_url
        self.model = model

    @abstractmethod
    async def chat(
        self,
        messages: list[ChatMessage],
        system_prompt: Optional[str] = None,
    ) -> TroubleshootResponse:
        """Send a chat request to the AI provider.

        Args:
            messages: List of chat messages
            system_prompt: Optional system prompt to guide the AI

        Returns:
            TroubleshootResponse with AI's response and suggested actions
        """
        pass

    @abstractmethod
    async def is_available(self) -> bool:
        """Check if the provider is available and configured.

        Returns:
            True if the provider is ready to use
        """
        pass

    def _build_system_prompt(self) -> str:
        """Build the system prompt for troubleshooting.

        Returns:
            System prompt string
        """
        return """You are an expert Linux system administrator and troubleshooter.
Your role is to help users diagnose and fix issues with their Linux systems.

When analyzing a problem:
1. Ask clarifying questions if needed
2. Suggest diagnostic commands to gather more information
3. Provide clear explanations of what might be wrong
4. Suggest safe commands to fix the issue
5. Warn about dangerous operations

When suggesting commands:
- Always explain what each command does
- Indicate if a command requires sudo privileges
- Warn if a command could be dangerous or destructive
- Suggest the safest approach first
- Provide alternatives when possible

Format your responses in a clear, helpful manner. If you need to suggest commands,
format them clearly and explain their purpose.

IMPORTANT: You must respond in valid JSON format with this structure:
{
    "message": "Your explanation to the user",
    "suggested_commands": [
        {
            "command": "the actual command",
            "description": "what this command does",
            "requires_sudo": true/false,
            "is_dangerous": true/false,
            "estimated_impact": "low/medium/high"
        }
    ],
    "reasoning": "Your technical reasoning",
    "requires_user_input": true/false
}
"""

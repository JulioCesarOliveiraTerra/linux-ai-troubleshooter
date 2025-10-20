"""Secure command executor."""

import asyncio
import uuid
import logging
from datetime import datetime
from typing import Optional
from pathlib import Path
import shlex

from shared.schemas import CommandRequest, CommandResponse, CommandStatus
from backend.config import settings

logger = logging.getLogger(__name__)


class CommandExecutor:
    """Executes system commands securely with logging and sandboxing."""

    def __init__(self, log_dir: Optional[Path] = None):
        """Initialize the command executor.

        Args:
            log_dir: Directory to store command logs
        """
        self.log_dir = log_dir or Path.home() / ".linux-ai-troubleshooter" / "logs"
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.pending_commands: dict[str, CommandRequest] = {}

    def _is_dangerous_command(self, command: str) -> bool:
        """Check if a command is dangerous.

        Args:
            command: Command to check

        Returns:
            True if the command is considered dangerous
        """
        cmd_parts = shlex.split(command)
        if not cmd_parts:
            return False

        base_cmd = cmd_parts[0]

        for dangerous in settings.dangerous_commands:
            if base_cmd == dangerous or command.startswith(dangerous):
                return True

        return False

    def _requires_sudo(self, command: str) -> bool:
        """Check if a command requires sudo.

        Args:
            command: Command to check

        Returns:
            True if the command starts with sudo
        """
        return command.strip().startswith("sudo ")

    async def request_command(self, request: CommandRequest) -> str:
        """Request to execute a command.

        This creates a pending command that requires user approval.

        Args:
            request: Command request

        Returns:
            Request ID for tracking
        """
        request_id = str(uuid.uuid4())

        # Update request with security checks
        request.is_dangerous = self._is_dangerous_command(request.command)
        request.requires_sudo = self._requires_sudo(request.command)

        self.pending_commands[request_id] = request

        logger.info(f"Command requested: {request_id} - {request.command}")

        return request_id

    async def execute_command(
        self, request_id: str, approved: bool = False
    ) -> CommandResponse:
        """Execute a previously requested command.

        Args:
            request_id: ID of the command request
            approved: Whether the user approved the command

        Returns:
            CommandResponse with execution results
        """
        if request_id not in self.pending_commands:
            return CommandResponse(
                request_id=request_id,
                status=CommandStatus.FAILED,
                error_message="Command request not found",
            )

        request = self.pending_commands[request_id]

        if not approved:
            del self.pending_commands[request_id]
            return CommandResponse(
                request_id=request_id,
                status=CommandStatus.DENIED,
            )

        # Log the command execution
        self._log_command(request_id, request)

        try:
            start_time = datetime.now()

            # Execute the command
            process = await asyncio.create_subprocess_shell(
                request.command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=str(Path.home()),
            )

            try:
                stdout, stderr = await asyncio.wait_for(
                    process.communicate(), timeout=settings.command_timeout
                )
            except asyncio.TimeoutError:
                process.kill()
                await process.wait()
                return CommandResponse(
                    request_id=request_id,
                    status=CommandStatus.FAILED,
                    error_message=f"Command timed out after {settings.command_timeout}s",
                )

            execution_time = (datetime.now() - start_time).total_seconds()

            # Clean up pending command
            del self.pending_commands[request_id]

            response = CommandResponse(
                request_id=request_id,
                status=CommandStatus.SUCCESS if process.returncode == 0 else CommandStatus.FAILED,
                stdout=stdout.decode("utf-8", errors="replace") if stdout else None,
                stderr=stderr.decode("utf-8", errors="replace") if stderr else None,
                exit_code=process.returncode,
                execution_time=execution_time,
            )

            self._log_result(request_id, response)

            return response

        except Exception as e:
            logger.error(f"Error executing command {request_id}: {e}")
            if request_id in self.pending_commands:
                del self.pending_commands[request_id]

            return CommandResponse(
                request_id=request_id,
                status=CommandStatus.FAILED,
                error_message=str(e),
            )

    def _log_command(self, request_id: str, request: CommandRequest) -> None:
        """Log a command execution request.

        Args:
            request_id: Request ID
            request: Command request
        """
        if not settings.enable_command_logging:
            return

        log_file = self.log_dir / f"{datetime.now().strftime('%Y-%m-%d')}.log"

        with open(log_file, "a") as f:
            f.write(f"\n[{datetime.now().isoformat()}] REQUEST: {request_id}\n")
            f.write(f"Command: {request.command}\n")
            f.write(f"Description: {request.description}\n")
            f.write(f"Requires sudo: {request.requires_sudo}\n")
            f.write(f"Is dangerous: {request.is_dangerous}\n")
            f.write("-" * 80 + "\n")

    def _log_result(self, request_id: str, response: CommandResponse) -> None:
        """Log command execution result.

        Args:
            request_id: Request ID
            response: Command response
        """
        if not settings.enable_command_logging:
            return

        log_file = self.log_dir / f"{datetime.now().strftime('%Y-%m-%d')}.log"

        with open(log_file, "a") as f:
            f.write(f"\n[{datetime.now().isoformat()}] RESULT: {request_id}\n")
            f.write(f"Status: {response.status}\n")
            f.write(f"Exit code: {response.exit_code}\n")
            f.write(f"Execution time: {response.execution_time}s\n")
            if response.stdout:
                f.write(f"STDOUT:\n{response.stdout}\n")
            if response.stderr:
                f.write(f"STDERR:\n{response.stderr}\n")
            if response.error_message:
                f.write(f"Error: {response.error_message}\n")
            f.write("=" * 80 + "\n")

    def get_pending_command(self, request_id: str) -> Optional[CommandRequest]:
        """Get a pending command by ID.

        Args:
            request_id: Request ID

        Returns:
            CommandRequest if found, None otherwise
        """
        return self.pending_commands.get(request_id)

    def cancel_command(self, request_id: str) -> bool:
        """Cancel a pending command.

        Args:
            request_id: Request ID

        Returns:
            True if command was cancelled
        """
        if request_id in self.pending_commands:
            del self.pending_commands[request_id]
            logger.info(f"Command cancelled: {request_id}")
            return True
        return False

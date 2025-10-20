"""System information gathering utilities."""

import os
import platform
import psutil
from shared.schemas import SystemInfo


async def get_system_info() -> SystemInfo:
    """Gather system information.

    Returns:
        SystemInfo object with current system details
    """
    # Get disk usage for root partition
    disk = psutil.disk_usage("/")
    disk_usage = {
        "total": disk.total,
        "used": disk.used,
        "free": disk.free,
        "percent": disk.percent,
    }

    # Get memory info
    memory = psutil.virtual_memory()

    return SystemInfo(
        os_name=platform.system(),
        os_version=platform.version(),
        kernel_version=platform.release(),
        hostname=platform.node(),
        cpu_count=psutil.cpu_count(logical=True),
        memory_total=memory.total,
        memory_available=memory.available,
        disk_usage=disk_usage,
    )


async def get_system_logs(lines: int = 50) -> str:
    """Get recent system logs using journalctl.

    Args:
        lines: Number of lines to retrieve

    Returns:
        Recent system log entries
    """
    try:
        import asyncio

        process = await asyncio.create_subprocess_shell(
            f"journalctl -n {lines} --no-pager",
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        stdout, stderr = await process.communicate()

        if process.returncode == 0:
            return stdout.decode("utf-8", errors="replace")
        else:
            return f"Error getting logs: {stderr.decode('utf-8', errors='replace')}"

    except Exception as e:
        return f"Error getting logs: {str(e)}"

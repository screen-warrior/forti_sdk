"""
FortiGate device management class for enterprise SDK.
Handles connection, system info retrieval, and session lifecycle.
"""
from typing import Optional, Dict, Any
from ..base import FortinetSession, FortinetAPIError

class FortiGate(FortinetSession):
    """
    Represents a FortiGate device session.
    Provides methods for device info and session management.
    """
    def __init__(self, host: str, username: str, password: str, vdom: Optional[str] = None, verify: bool = True, timeout: int = 10):
        super().__init__(host, username, password, verify, timeout)
        self.vdom = vdom

    def get_system_status(self) -> Dict[str, Any]:
        """Retrieve system status (model, version, serial, etc)."""
        path = "/api/v2/monitor/system/status"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.request("GET", path, params=params)

    def get_license_info(self) -> Dict[str, Any]:
        """Retrieve license information."""
        path = "/api/v2/monitor/license/status"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.request("GET", path, params=params)

    def get_firmware_version(self) -> str:
        """Get firmware version string."""
        status = self.get_system_status()
        return status.get("version", "unknown")

    def __repr__(self) -> str:
        return f"<FortiGate host={self.host} vdom={self.vdom or 'root'}>"

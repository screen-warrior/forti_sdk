"""
Commit/apply module for Fortinet SDK (enterprise-grade).
Handles configuration save/apply and backup/restore.
"""
from typing import Optional, Dict, Any
from ..base import FortinetSession, FortinetAPIError

class Commit:
    """
    Handles commit/apply operations for FortiGate devices.
    """
    def __init__(self, session: FortinetSession, vdom: Optional[str] = None):
        self.session = session
        self.vdom = vdom

    def save(self) -> Dict[str, Any]:
        """Save the current configuration (if supported)."""
        # FortiGate auto-saves, but explicit save can be triggered for some models
        path = "/api/v2/monitor/system/config/backup"
        params = {"vdom": self.vdom, "scope": "global"} if self.vdom else {"scope": "global"}
        return self.session.request("GET", path, params=params)

    def backup(self, destination: str = "local") -> Dict[str, Any]:
        """Backup configuration to specified destination (local, usb, etc)."""
        path = "/api/v2/monitor/system/config/backup"
        params = {"destination": destination}
        if self.vdom:
            params["vdom"] = self.vdom
        return self.session.request("GET", path, params=params)

    def restore(self, source: str, file_content: bytes) -> Dict[str, Any]:
        """Restore configuration from a file (advanced, use with caution)."""
        path = "/api/v2/monitor/system/config/restore"
        params = {"source": source}
        files = {"file": ("config.conf", file_content)}
        if self.vdom:
            params["vdom"] = self.vdom
        return self.session.request("POST", path, params=params, files=files)

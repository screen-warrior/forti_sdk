"""
Logging module for Fortinet SDK (enterprise-grade).
Retrieves event and traffic logs with advanced filtering.
"""
from typing import Optional, Dict, Any, List
from ..base import FortinetSession, FortinetAPIError

class Log:
    """
    Handles log retrieval for FortiGate devices.
    """
    def __init__(self, session: FortinetSession, vdom: Optional[str] = None):
        self.session = session
        self.vdom = vdom

    def get_traffic_logs(self, filter_: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Retrieve traffic logs with optional filter and limit."""
        path = "/api/v2/monitor/log/traffic"
        params = {"vdom": self.vdom, "filter": filter_, "limit": limit} if self.vdom else {"filter": filter_, "limit": limit}
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}
        resp = self.session.request("GET", path, params=params)
        return resp.get("results", []) if isinstance(resp, dict) else []

    def get_event_logs(self, filter_: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Retrieve event logs with optional filter and limit."""
        path = "/api/v2/monitor/log/event"
        params = {"vdom": self.vdom, "filter": filter_, "limit": limit} if self.vdom else {"filter": filter_, "limit": limit}
        params = {k: v for k, v in params.items() if v is not None}
        resp = self.session.request("GET", path, params=params)
        return resp.get("results", []) if isinstance(resp, dict) else []

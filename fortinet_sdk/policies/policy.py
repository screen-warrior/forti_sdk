"""
Policy management for Fortinet SDK (enterprise-grade).
Supports CRUD for firewall policies with extensible design.
"""
from typing import Optional, Dict, Any, List
from ..base import FortinetSession, FortinetAPIError

class Policy:
    """
    Represents a Fortinet firewall policy and provides CRUD operations.
    """
    def __init__(self, session: FortinetSession, vdom: Optional[str] = None):
        self.session = session
        self.vdom = vdom

    def create(self, policy_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a firewall policy. policy_data should match FortiGate API schema."""
        path = "/api/v2/cmdb/firewall/policy"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.session.request("POST", path, params=params, json=policy_data)

    def get(self, policy_id: Optional[int] = None) -> Dict[str, Any]:
        """Get one or all firewall policies."""
        path = "/api/v2/cmdb/firewall/policy"
        if policy_id is not None:
            path += f"/{policy_id}"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.session.request("GET", path, params=params)

    def update(self, policy_id: int, policy_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a firewall policy by ID."""
        path = f"/api/v2/cmdb/firewall/policy/{policy_id}"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.session.request("PUT", path, params=params, json=policy_data)

    def delete(self, policy_id: int) -> Dict[str, Any]:
        """Delete a firewall policy by ID."""
        path = f"/api/v2/cmdb/firewall/policy/{policy_id}"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.session.request("DELETE", path, params=params)

    def list(self) -> List[Dict[str, Any]]:
        """List all firewall policies."""
        resp = self.get()
        return resp.get("results", []) if isinstance(resp, dict) else []

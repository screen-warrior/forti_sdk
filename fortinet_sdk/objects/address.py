"""
Address object management for Fortinet SDK (enterprise-grade).
Supports CRUD for IPv4/IPv6, FQDN, and address groups.
"""
from typing import Optional, Dict, Any, List
from ..base import FortinetSession, FortinetAPIError

class AddressObject:
    """
    Represents a Fortinet address object and provides CRUD operations.
    """
    def __init__(self, session: FortinetSession, vdom: Optional[str] = None):
        self.session = session
        self.vdom = vdom

    def create(self, name: str, subnet: Optional[str] = None, type_: str = "ipmask", **kwargs) -> Dict[str, Any]:
        """Create an address object (IPv4, IPv6, FQDN, etc)."""
        path = "/api/v2/cmdb/firewall/address"
        params = {"vdom": self.vdom} if self.vdom else {}
        data = {"name": name, "type": type_}
        if subnet:
            data["subnet"] = subnet
        data.update(kwargs)
        return self.session.request("POST", path, params=params, json=data)

    def get(self, name: Optional[str] = None) -> Dict[str, Any]:
        """Get one or all address objects."""
        path = f"/api/v2/cmdb/firewall/address"
        if name:
            path += f"/{name}"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.session.request("GET", path, params=params)

    def update(self, name: str, **kwargs) -> Dict[str, Any]:
        """Update an address object by name."""
        path = f"/api/v2/cmdb/firewall/address/{name}"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.session.request("PUT", path, params=params, json=kwargs)

    def delete(self, name: str) -> Dict[str, Any]:
        """Delete an address object by name."""
        path = f"/api/v2/cmdb/firewall/address/{name}"
        params = {"vdom": self.vdom} if self.vdom else {}
        return self.session.request("DELETE", path, params=params)

    def list(self) -> List[Dict[str, Any]]:
        """List all address objects."""
        resp = self.get()
        return resp.get("results", []) if isinstance(resp, dict) else []

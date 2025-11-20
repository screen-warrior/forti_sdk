"""
Base REST API/session class for Fortinet SDK.
Handles authentication, session, requests, error handling, and logging.
"""
import requests
from typing import Optional, Dict, Any

class FortinetAPIError(Exception):
    """Custom exception for Fortinet SDK errors."""
    pass

class FortinetSession:
    """
    Base session for Fortinet REST API communication.
    Handles login, logout, request sending, and error handling.
    """
    def __init__(self, host: str, username: str, password: str, verify: bool = True, timeout: int = 10):
        self.host = host.rstrip('/')
        self.username = username
        self.password = password
        self.verify = verify
        self.timeout = timeout
        self.session = requests.Session()
        self.session.verify = verify
        self.token: Optional[str] = None

    def login(self) -> None:
        """Authenticate and store session token."""
        url = f"{self.host}/logincheck"
        data = {'username': self.username, 'secretkey': self.password}
        resp = self.session.post(url, data=data, timeout=self.timeout)
        if resp.status_code != 200 or 'APSCOOKIE_' not in resp.cookies:
            raise FortinetAPIError(f"Login failed: {resp.text}")
        self.token = resp.cookies.get_dict().get('APSCOOKIE_')

    def logout(self) -> None:
        """Logout and close session."""
        url = f"{self.host}/logout"
        self.session.get(url, timeout=self.timeout)
        self.session.close()
        self.token = None

    def request(self, method: str, path: str, **kwargs) -> Any:
        """Send a REST API request with error handling."""
        url = f"{self.host}{path}"
        resp = self.session.request(method, url, timeout=self.timeout, **kwargs)
        if not resp.ok:
            raise FortinetAPIError(f"Request failed: {resp.status_code} {resp.text}")
        try:
            return resp.json()
        except Exception:
            return resp.text

    def __enter__(self):
        self.login()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.logout()

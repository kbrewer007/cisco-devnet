# lib/restconf_client.py
import requests
import urllib3

HEADERS = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}


class RestconfClient:
    def __init__(self, host, username, password, port=443, verify_ssl=False, **kwargs):
        self.base = f"https://{host}:{port}/restconf"
        self.session = requests.Session()
        self.session.auth = (username, password)
        self.session.headers.update(HEADERS)
        self.session.verify = verify_ssl
        if not verify_ssl:
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    def _url(self, path):
        return f"{self.base}/data/{path}"

    def get(self, path):
        r = self.session.get(self._url(path), timeout=30)
        if r.status_code == 404:
            return None
        r.raise_for_status()
        return r.json()

    def put(self, path, payload):
        """Create or replace a resource."""
        r = self.session.put(self._url(path), json=payload, timeout=30)
        r.raise_for_status()
        return r.status_code

    def patch(self, path, payload):
        """Merge into an existing resource."""
        r = self.session.patch(self._url(path), json=payload, timeout=30)
        r.raise_for_status()
        return r.status_code

    def post(self, path, payload):
        r = self.session.post(self._url(path), json=payload, timeout=30)
        r.raise_for_status()
        return r.status_code

    def delete(self, path):
        r = self.session.delete(self._url(path), timeout=30)
        r.raise_for_status()
        return r.status_code

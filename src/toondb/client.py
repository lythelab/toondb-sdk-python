import os
import requests
from requests.auth import HTTPBasicAuth
from requests.exceptions import RequestException, Timeout, ConnectionError
from .errors import ToonDBError, ToonDBAuthError, ToonDBResponseError, ToonDBNetworkError

class ToonDBClient:
    def __init__(self, base_url=None, username=None, password=None):
        self.base_url = base_url or os.environ.get("TOONDB_URL", "http://localhost:8080")
        self.username = username or os.environ.get("TOONDB_USER", "")
        self.password = password or os.environ.get("TOONDB_PASS", "")
        
        # Remove trailing slash
        if self.base_url.endswith("/"):
            self.base_url = self.base_url[:-1]

    def _request(self, method, path, json_data=None):
        url = f"{self.base_url}{path}"
        auth = HTTPBasicAuth(self.username, self.password) if self.username or self.password else None
        headers = {"Content-Type": "application/json"}
        
        try:
            response = requests.request(
                method, 
                url, 
                auth=auth, 
                headers=headers, 
                json=json_data,
                timeout=30
            )
        except (Timeout, ConnectionError) as e:
            raise ToonDBNetworkError(f"Network error: {str(e)}") from e
        except RequestException as e:
            raise ToonDBNetworkError(f"Request failed: {str(e)}") from e

        if response.status_code == 401:
            raise ToonDBAuthError("Authentication failed (401 Unauthorized)")
            
        if not response.ok:
            try:
                error_body = response.json()
            except ValueError:
                error_body = response.text
                
            raise ToonDBResponseError(
                f"HTTP {response.status_code}: {response.reason}",
                status_code=response.status_code,
                response_body=error_body
            )
            
        return response.json() if response.content else None

    def health(self):
        return self._request("GET", "/health")

    def create_collection(self, collection, schema=None):
        payload = {"name": collection}
        if schema is not None:
            payload["schema"] = schema
        return self._request("POST", "/collections", payload)

    def update_collection_schema(self, collection, schema):
        return self._request("PUT", f"/collections/{collection}/schema", schema)

    def insert(self, collection, doc):
        return self._request("POST", f"/collections/{collection}/docs", doc)

    def find(self, collection, filter=None):
        payload = filter or {}
        return self._request("POST", f"/collections/{collection}/find", payload)

    def update(self, collection, filter, patch):
        payload = {"filter": filter, "patch": patch}
        return self._request("POST", f"/collections/{collection}/update", payload)

    def delete(self, collection, filter):
        payload = filter or {}
        return self._request("POST", f"/collections/{collection}/delete", payload)

    def dump(self, collection):
        return self._request("GET", f"/collections/{collection}/dump")

    def bridge(self, request):
        return self._request("POST", "/bridge", request)

    def execute(self, action, payload):
        return self._request("POST", f"/execute/{action}", payload)

    def shutdown(self):
        return self._request("POST", "/shutdown")

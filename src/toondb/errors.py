class ToonDBError(Exception):
    """Base exception for ToonDB errors."""
    pass

class ToonDBAuthError(ToonDBError):
    """Raised when authentication fails (HTTP 401)."""
    pass

class ToonDBResponseError(ToonDBError):
    """Raised for API or HTTP response errors other than 401."""
    def __init__(self, message, status_code=None, response_body=None):
        super().__init__(message)
        self.status_code = status_code
        self.response_body = response_body

class ToonDBNetworkError(ToonDBError):
    """Raised for connection timeouts or failures."""
    pass

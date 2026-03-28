import pytest
from unittest.mock import patch, Mock
import requests
from src.toondb.client import ToonDBClient
from src.toondb.errors import ToonDBAuthError, ToonDBResponseError, ToonDBNetworkError

def test_client_init():
    client = ToonDBClient("http://test.local", "user", "pass")
    assert client.base_url == "http://test.local"
    assert client.username == "user"
    assert client.password == "pass"

def test_client_init_strips_trailing_slash():
    client = ToonDBClient("http://test.local/")
    assert client.base_url == "http://test.local"

@patch("src.toondb.client.requests.request")
def test_health(mock_request):
    mock_response = Mock()
    mock_response.ok = True
    mock_response.status_code = 200
    mock_response.content = b'{"status": "ok"}'
    mock_response.json.return_value = {"status": "ok"}
    mock_request.return_value = mock_response

    client = ToonDBClient("http://test.local")
    result = client.health()
    
    assert result == {"status": "ok"}
    mock_request.assert_called_once_with(
        "GET", "http://test.local/health", 
        auth=None, headers={"Content-Type": "application/json"}, 
        json=None, timeout=30
    )

@patch("src.toondb.client.requests.request")
def test_auth_error(mock_request):
    mock_response = Mock()
    mock_response.status_code = 401
    mock_request.return_value = mock_response

    client = ToonDBClient("http://test.local")
    with pytest.raises(ToonDBAuthError):
        client.health()

@patch("src.toondb.client.requests.request")
def test_response_error(mock_request):
    mock_response = Mock()
    mock_response.ok = False
    mock_response.status_code = 500
    mock_response.reason = "Internal Server Error"
    mock_response.json.return_value = {"error": "bad"}
    mock_request.return_value = mock_response

    client = ToonDBClient("http://test.local")
    with pytest.raises(ToonDBResponseError) as exc:
        client.health()
    
    assert exc.value.status_code == 500
    assert exc.value.response_body == {"error": "bad"}

@patch("src.toondb.client.requests.request")
def test_network_error(mock_request):
    mock_request.side_effect = requests.exceptions.ConnectionError("Connection refused")

    client = ToonDBClient("http://test.local")
    with pytest.raises(ToonDBNetworkError):
        client.health()

@patch("src.toondb.client.requests.request")
def test_insert(mock_request):
    mock_response = Mock()
    mock_response.ok = True
    mock_response.content = b'{"inserted": 1}'
    mock_response.json.return_value = {"inserted": 1}
    mock_request.return_value = mock_response

    client = ToonDBClient("http://test.local")
    result = client.insert("users", {"name": "Test"})
    
    assert result == {"inserted": 1}
    mock_request.assert_called_once_with(
        "POST", "http://test.local/collections/users/docs", 
        auth=None, headers={"Content-Type": "application/json"}, 
        json={"name": "Test"}, timeout=30
    )

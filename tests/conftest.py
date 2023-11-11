import os
import time
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient
from httpx import AsyncClient

from service.api.models.logger import Logger
from service.app import app

try:
    from .temp_env_var import ENV_VARS_TO_SUSPEND, TEMP_ENV_VARS
except ImportError:
    TEMP_ENV_VARS = {}
    ENV_VARS_TO_SUSPEND = []


@pytest.fixture(scope="module")
def test_app():
    """
    This fixture provides a TestClient instance for testing the app.
    """
    client = TestClient(app)
    yield client  # testing happens here



@pytest.fixture(scope="session", autouse=True)
def tests_setup_and_teardown():
    """
    This fixture is executed before the first test and sets up the environment variables.
    """
    # Will be executed before the first test
    old_environ = dict(os.environ)
    os.environ.update(TEMP_ENV_VARS)
    for env_var in ENV_VARS_TO_SUSPEND:
        os.environ.pop(env_var, default=None)

    yield
    # Will be executed after the last test
    os.environ.clear()
    os.environ.update(old_environ)

@pytest.fixture(autouse=True)
def setup_logging(caplog):
    """
    Set up logging configuration.
    """
    logger = Logger("test_logger")
    logger.logger_instance.addHandler(caplog.handler)


def mock_get(url, headers=None, auth=None, data=None, json=None,
              custom_curl_my_ip_response=None):
    """
    Mocks a POST request to a given URL.

    Args:
        url (str): The URL to mock the POST request to.
        headers (dict, optional): The headers for the request. Defaults to None.
        auth (tuple, optional): The authentication credentials. Defaults to None.
        data (dict, optional): The request data. Defaults to None.
        json (dict, optional): The request JSON data. Defaults to None.
        custom_curl_my_ip_response (dict, optional): Custom response for the given URL. Defaults to {}.

    Returns:
        Mock: The mock response object.
    """
    # Define mock responses based on URL
    if custom_curl_my_ip_response is None:
        custom_curl_my_ip_response = b"12.34.56.78"
    mock_responses = {
        'https://curlmyip.org': custom_curl_my_ip_response,
    }

    # Create a mock response object
    mock_response = Mock()
    mock_response.status_code = 200
    # Get the corresponding response based on the URL
    mock_response.return_value = mock_responses.get(url, {})
    mock_response.headers.return_value = {
        "host": "localhost:1234",
        "connection": "keep-alice"
    }
    return mock_response

@pytest.fixture
def mock_httpx_asyncclient(mocker, request):
    """
    Fixture for mocking HTTP requests using httpx library.
    
    Args:
        mocker: The mocker object for mocking.
        request: The request object containing the parameter for custom_curl_my_ip_response.
        
    Returns:
        AsyncClient: The mocked AsyncClient object.
    """
    # Set the custom_oneview_json_response based on the request parameter
    custom_curl_my_ip_response = request.param

    # Create a mock for the requests library
    mocker.patch.object(AsyncClient, 'get', side_effect=lambda url, *args, **kwargs: mock_get(
        url, custom_curl_my_ip_response=custom_curl_my_ip_response, *args, **kwargs))
    mocker.patch.object(AsyncClient, 'put')
    mocker.patch.object(AsyncClient, 'delete')
    mocker.patch.object(AsyncClient, 'post')

    return AsyncClient
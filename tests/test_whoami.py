"""
This module contains test cases for the info endpoint.
"""
from logging import LogRecord
from typing import List, cast
from unittest.mock import patch

from httpx import AsyncClient

WHOAMI_BASE_ENDPOINT = "/whoami"
HOST = "localhost:1234"

def test_get_whoami_incorrect_header_401(test_app):
    """
    Test case for checking incorrect header with status code 401.
    
    Args:
        test_app: The test application object from the pytest fixture.
    """
    headers = {"service-gateway-access-token": "Bearer incorrect_token"}
    response = test_app.get(WHOAMI_BASE_ENDPOINT, headers=headers)
    assert response.status_code == 401
    assert response.json() == {"detail": "Headers are invalid or unauthenticated."}

def test_get_whoami_missing_parameter_422(test_app):
    """
    Test case for checking missing parameter with status code 422.
    
    Args:
        test_app: The test application object from the pytest fixture.
    """
    headers = {"some-randome-header": "Bearer incorrect_token"}

    response = test_app.get(WHOAMI_BASE_ENDPOINT, headers=headers)

    assert response.status_code == 422
    assert response.json() == {'detail': [
        {'input': None,
         'loc': ['header', 'service-gateway-access-token'],
         'msg': 'Field required',
         'type': 'missing',
         'url': 'https://errors.pydantic.dev/2.4/v/missing'},
         ]}

def test_whoami_200_with_logging(test_app, caplog):
    with patch.object(AsyncClient, 'get') as mock_get:
        mock_get.return_value.status = 200
        mock_get.return_value.content = b"123.45.67.89"
        mock_get.return_value.headers = {
            "host": HOST,
            "connection": "keep-alice"
        }

        headers = {"service-gateway-access-token": "dotenvsecret123"}
        response = test_app.get(f"{WHOAMI_BASE_ENDPOINT}", headers=headers)
        
        json_resp = response.json()
        assert response.status_code == 200
        assert json_resp["status"] == "Healthy"
        assert json_resp["time"] != ""
        assert json_resp["message"] == "Successfully returned whoami."
        content = json_resp["content"]
        assert content["ip"] == "testclient"
        assert content["acess_route"] == []
        assert content["headers"]["host"] == "testserver"
        assert content["headers"]["accept"] == "*/*"
        assert content["headers"]["service-gateway-access-token"] == "dotenvsecret123"
        assert content["curlmyip_response_content"] == "123.45.67.89"
        assert content["curlmyip_response_headers"] == {
                                                        "host": HOST,
                                                        "connection": "keep-alice"
                                                    }
    
    logrecords = cast(List[LogRecord], caplog.records)
    assert len(logrecords) == 3
    assert "request-id" in logrecords[0].message
    assert "b'123.45.67.89'" in logrecords[0].message
    assert logrecords[0].levelname == 'INFO'
    assert "Non-200 response when calling curlmyip." in logrecords[1].message
    assert logrecords[1].levelname == 'DEBUG'
    assert "Returned content: " in logrecords[2].message
    assert logrecords[2].levelname == 'DEBUG'

def test_whoami_200_with_logging_bad_curlmyip(test_app, caplog):
    with patch.object(AsyncClient, 'get') as mock_get:
        mock_get.return_value.status = 400
        mock_get.return_value.content = b"Down"
        mock_get.return_value.headers = {
            "host": HOST,
            "connection": "keep-alice"
        }

        headers = {"service-gateway-access-token": "dotenvsecret123"}
        response = test_app.get(f"{WHOAMI_BASE_ENDPOINT}", headers=headers)
        
        json_resp = response.json()
        assert response.status_code == 200
        assert json_resp["status"] == "Healthy"
        assert json_resp["time"] != ""
        assert json_resp["message"] == "Successfully returned whoami."
        content = json_resp["content"]
        assert content["ip"] == "testclient"
        assert content["acess_route"] == []
        assert content["headers"]["host"] == "testserver"
        assert content["headers"]["accept"] == "*/*"
        assert content["headers"]["service-gateway-access-token"] == "dotenvsecret123"
        assert content["curlmyip_response_content"] == "Down"
        assert content["curlmyip_response_headers"] == {
                                                        "host": HOST,
                                                        "connection": "keep-alice"
                                                    }
    
    logrecords = cast(List[LogRecord], caplog.records)
    assert len(logrecords) == 3
    assert "request-id" in logrecords[0].message
    assert "Down" in logrecords[0].message
    assert logrecords[0].levelname == 'INFO'
    assert "Non-200 response when calling curlmyip." in logrecords[1].message
    assert logrecords[1].levelname == 'DEBUG'
    assert "Returned content: " in logrecords[2].message
    assert logrecords[2].levelname == 'DEBUG'

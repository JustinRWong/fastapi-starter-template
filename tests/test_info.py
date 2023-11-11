"""
This module contains test cases for the info endpoint.
"""
from logging import LogRecord
from typing import List, cast

INFO_BASE_ENDPOINT = "/info"

def test_get_info_incorrect_header_401(test_app):
    """
    Test case for checking incorrect header with status code 401.
    
    Args:
        test_app: The test application object from the pytest fixture.
    """
    headers = {"service-gateway-access-token": "Bearer incorrect_token"}
    response = test_app.get(INFO_BASE_ENDPOINT, headers=headers)
    assert response.status_code == 401
    assert response.json() == {"detail": "Headers are invalid or unauthenticated."}

def test_get_info_missing_parameter_422(test_app):
    """
    Test case for checking missing parameter with status code 422.
    
    Args:
        test_app: The test application object from the pytest fixture.
    """
    headers = {"some-randome-header": "Bearer incorrect_token"}

    response = test_app.get(INFO_BASE_ENDPOINT, headers=headers)

    assert response.status_code == 422
    assert response.json() == {'detail': [
        {'input': None,
         'loc': ['header', 'service-gateway-access-token'],
         'msg': 'Field required',
         'type': 'missing',
         'url': 'https://errors.pydantic.dev/2.4/v/missing'},
         ]}

def test_get_info_info_correct_header_200(test_app, caplog):
    """
    Test case for checking correct header with status code 200.
    
    Args:
        test_app: The test application object from the pytest fixture.
    """
    headers = {"service-gateway-access-token": "dotenvsecret123"}
    response = test_app.get(f"{INFO_BASE_ENDPOINT}/info", headers=headers)

    json_resp = response.json()
    assert response.status_code == 200
    assert json_resp["status"] == "Healthy"
    assert json_resp["time"] != ""
    assert json_resp["message"] == "Successfully retrieved app info."
    assert json_resp["content"] == {
                                    "app_name": "NMC Fast API Starter Test App",
                                    "environment": "test",
                                    # settings come from .env file
                                    "settings": {
                                        "app_name": "Neon Money Club Fast API Starter Kit",
                                        "environment": "stg/uat",
                                        "info_router_enabled": True,
                                        "slack_webhook_endpoint": "hello",
                                        "service_gateway_access_token": "dotenvsecret123",
                                        "whoami_router_enabled": True
                                        }
                                }

    logrecords = cast(List[LogRecord], caplog.records)
    for record in logrecords:
        if record.levelname == 'DEBUG':
            assert "Request ID: " in record.message
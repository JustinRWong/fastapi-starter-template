"""
This module contains the settings for the Neon Money Club Fast API Starter Kit.
"""
import os

from pydantic import ConfigDict
from pydantic_settings import BaseSettings


def convert_to_bool(envvar_input):
    """
    Converts the given environment variable input to a boolean value.

    Args:
        envvar_input (str): The environment variable input to be converted.

    Returns:
        bool: True if the input is 'true' (case-insensitive), False otherwise.
    """
    return envvar_input.lower() == 'true'


class Settings(BaseSettings):
    """
    This class represents the settings for the Neon Money Club Fast API Starter Kit.

    Ideally, this includes all environment variables.
    """
    # https://fastapi.tiangolo.com/advanced/settings/#the-config-file
    app_name: str = os.environ.get("APP_NAME", "Neon Money Club Fast API Starter Kit")
    environment: str = os.environ.get("ENVIRONMENT")
    info_router_enabled: bool = convert_to_bool(os.environ.get("INFO_ROUTER_ENABLED", "False"))
    slack_webhook_endpoint: str = os.environ.get("SLACK_WEBHOOK_ENDPOINT")
    service_gateway_access_token: str = os.environ.get("SERVICE_GATEWAY_ACCESS_TOKEN", 'defaultaccess123')

    # Add feature flags here:
    whoami_router_enabled: bool = convert_to_bool(os.environ.get("WHOAMI_ROUTER_ENABLED", "True"))


    model_config = ConfigDict(from_attributes=True)
    # https://docs.pydantic.dev/2.4/api/pydantic_settings/#pydantic_settings.BaseSettings
    model_config["env_file"] = ".env"

"""
This module contains the settings for the Neon Money Club Fast API Starter Kit.
"""

from pydantic import ConfigDict, Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    This class represents the settings for the Neon Money Club Fast API Starter Kit.

    Ideally, this includes all environment variables.
    """
    # https://fastapi.tiangolo.com/advanced/settings/#the-config-file
    app_name: str = "Neon Money Club Fast API Starter Kit"
    environment: str  # set by environment variables
    info_router_enabled: bool
    slack_webhook_endpoint: str = Field(None)
    service_gateway_access_token: str = Field(None)

    model_config = ConfigDict(from_attributes=True)
    # https://docs.pydantic.dev/2.4/api/pydantic_settings/#pydantic_settings.BaseSettings
    model_config["env_file"] = ".env.staging"

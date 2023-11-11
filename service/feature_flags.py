"""
This module contains feature flag settings for the service.
"""
import os

from service.settings import Settings

GLOBAL_SETTINGS = Settings()

def convert_to_bool(envvar_input):
    """
    Converts the given environment variable input to a boolean value.

    Args:
        envvar_input (str): The environment variable input to be converted.

    Returns:
        bool: True if the input is 'true' (case-insensitive), False otherwise.
    """
    return envvar_input.lower() == 'true'

SLACK_WEBHOOK_ENDPOINT = os.getenv('SLACK_WEBHOOK_ENDPOINT', None)
LOG_INFO = 'INFO'
LOG_WARN = 'WARNING'
LOG_ERROR = 'ERROR'
LOG_DEBUG = 'DEBUG'

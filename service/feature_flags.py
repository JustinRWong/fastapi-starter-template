"""
This module contains feature flag settings for the service.
"""
import os

from service.settings import Settings

GLOBAL_SETTINGS = Settings()

SLACK_WEBHOOK_ENDPOINT = os.getenv('SLACK_WEBHOOK_ENDPOINT', None)
LOG_INFO = 'INFO'
LOG_WARN = 'WARNING'
LOG_ERROR = 'ERROR'
LOG_DEBUG = 'DEBUG'

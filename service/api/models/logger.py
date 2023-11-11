"""
This module provides a wrapper class for logging and includes various logging functionalities.
"""
import json
import logging
import os
import sys
import time
from contextlib import contextmanager
from datetime import datetime
from urllib.parse import unquote

import httpx
from fastapi import Request

from service.feature_flags import (LOG_DEBUG, LOG_ERROR, LOG_WARN,
                                   SLACK_WEBHOOK_ENDPOINT)

# def stringify_dict(d: dict) -> str:
#     """
#     Stringifies dictionary into a string for printing
#     """
#     return json.dumps(d, indent=4, sort_keys=True)


@contextmanager
def timer(name):
    """
    Measures the execution time of a code block.

    Args:
        name (str): The name of the code block.

    Yields:
        None

    Example:
        with timer("my_code_block"):
            # code block to measure execution time
    """
    t0 = time.time()
    yield
    print(f"{name} done in {time.time() - t0:.3f} seconds.")


class Logger():
    '''
    Wrapper class for logging.

    Supported message levesl include:
    - DEBUG
    - INFO
    - WARNING
    - ERROR
    - CRITICAL
    '''
    logger_instance = None

    def __init__(self, logger_name: str):
        # https://stackoverflow.com/questions/20240464/python-logging-file-is-not-working-when-using-logging-basicconfig
        self.logger_instance = logging.getLogger(logger_name)
        self.logger_instance.setLevel(logging.DEBUG)

        logging_handler = None
        logging_handler = logging.StreamHandler(sys.stdout)

        formatter = logging.Formatter(
            '[%(levelname)s] [%(asctime)s] [%(name)s] %(message)s')
        logging_handler.setFormatter(formatter)

        self.logger_instance.addHandler(logging_handler)

    def debug(self, message):
        """
        Logs a debug message.

        Args:
            message (str): The debug message to log.

        Returns:
            None
        """
        self.logger_instance.debug(message)

    def info(self, message):
        """
        Logs an info message.

        Args:
            message (str): The debug message to log.

        Returns:
            None
        """
        self.logger_instance.info(message)

    def warning(self, message):
        """
        Logs a warning message.

        Args:
            message (str): The debug message to log.

        Returns:
            None
        """
        self.logger_instance.warning(message)

    def error(self, message):
        """
        Logs an eroor message.

        Args:
            message (str): The debug message to log.

        Returns:
            None
        """
        self.logger_instance.error(message)

    def critical(self, message):
        """
        Logs a critical error message.

        Args:
            message (str): The debug message to log.

        Returns:
            None
        """
        self.logger_instance.critical(message)

    async def print_to_webhook(self, message, level):
        """
        Sends a message to a webhook based on the specified level.

        Args:
            message (str): The message to send.
            level (str): The log level.

        Returns:
            None
        """
        if LOG_ERROR == level or LOG_WARN == level:
            payload = '{"text": "%s"}' % message
            response = await httpx.post(SLACK_WEBHOOK_ENDPOINT, data=payload)
            print(response.text)

    def print_log(self, message:str, data, request: Request, user, level:str, current_request_id, response_code=None):
        """
        Logs a message with additional information.

        Args:
            message (str): The message to log.
            data: Additional data to include in the log.
            request: The request object.
            user: The user associated with the log.
            level (str): The log level.
            current_request_id: The ID of the current request.
            response_code (Optional[int]): The response code (default: None).

        Returns:
            None
        """
        date = datetime.now()
        if request is not None:
            full_path = unquote(request.scope['path'])
            method = request.method
        else:
            method = ''
            full_path = ''
        payload = f"[{level}] [{date}] [{method}] [{response_code}] [request-id {current_request_id}] - {full_path} - {message} - {data} - {user}"
        app_settings = os.getenv('APP_SETTINGS')
        if LOG_DEBUG == level and app_settings == 'config.ProductionConfig':
            return
        print(payload)
        return f"[request-id {current_request_id}] - {full_path} - {message} - {data} - {user}"
        # print_to_webhook(payload, level)

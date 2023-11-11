import json
import logging
import os
import sys
import time
from contextlib import contextmanager
from datetime import datetime

from service.feature_flags import (LOG_DEBUG, LOG_ERROR, LOG_INFO, LOG_WARN,
                                   SLACK_WEBHOOK_ENDPOINT)


def stringify_dict(d: dict) -> None:
    """
    Stringifies dictionary into a string for printing
    """
    return json.dumps(d, indent=4, sort_keys=True)


@contextmanager
def timer(name):
    t0 = time.time()
    yield
    print('{0} done in {1:.3f} seconds.'.format(name, time.time() - t0))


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
    logger = None

    def __init__(self, logger_name: str):
        # https://stackoverflow.com/questions/20240464/python-logging-file-is-not-working-when-using-logging-basicconfig
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(logging.DEBUG)

        logging_handler = None
        logging_handler = logging.StreamHandler(sys.stdout)

        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        logging_handler.setFormatter(formatter)

        self.logger.addHandler(logging_handler)

    def debug(self, message):
        self.logger.debug(message)

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)

    def critical(self, message):
        self.logger.critical(message)

    def print_to_webhook(message, level):
        if LOG_ERROR == level or LOG_WARN == level:
            payload = '{"text": "%s"}' % message
            response = requests.post(SLACK_WEBHOOK_ENDPOINT, data=payload)
            print(response.text)

    def print_log(message, data, request, user, level, response_code=None):
        date = datetime.now()
        if request is not None:
            full_path = unquote(request.full_path)
            method = request.method
        else:
            method = ''
            full_path = ''
        payload = '[{0}] [{1}] [{2}] [{3}] - {4} - {5} - {6} - {7} - request-id {8}'.format(level, date, method, response_code,
                                                                                            full_path, message, data, user,
                                                                                            current_request_id())
        app_settings = os.getenv('APP_SETTINGS')
        if LOG_DEBUG == level and app_settings == 'config.ProductionConfig':
            return
        print(payload)
        # print_to_webhook(payload, level)

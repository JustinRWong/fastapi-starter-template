"""
This module is responsible for setting up the application.
"""
from functools import lru_cache

from dotenv import load_dotenv

from service.settings import Settings

load_dotenv()  # load .env file


@lru_cache()
def get_settings():
    """
    Retrieve and return the application settings.
    
    Returns:
        Settings: The application settings.
    """
    return Settings()

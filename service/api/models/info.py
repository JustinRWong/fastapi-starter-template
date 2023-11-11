"""
This module contains the Info class, which represents information about the application.
"""
from pydantic import BaseModel, ConfigDict

from service.settings import Settings


class Info(BaseModel):
    """
    This class represents information about the application.
    """
    app_name: str
    environment: str
    settings: Settings
    
    model_config = ConfigDict(json_schema_extra={
        "example": {
            "app_name": "Fast API Sample.",
            "environment": "dev",
            "settings": {"app_name": "hello"}
        }
    })

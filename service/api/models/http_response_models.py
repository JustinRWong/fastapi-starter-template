"""
This module defines the HTTP response models used in the API.
"""
from datetime import datetime
from typing import Union

from pydantic import BaseModel, ConfigDict

from service.api.models.info import Info
from service.api.models.whoami import Whoami


class Response(BaseModel):
    """
    Represents the standard HTTP response for this FastAPI app.
    """
    # Standardize Responses to include a status, time, and response content.
    status: str
    time: datetime = datetime.now()  # default value if not specified
    message: str
    # Additional content for returned responses should be imported from other files in service.api.models.
    content: Union[Info, dict] = {}

    model_config = ConfigDict(json_schema_extra={
        "example": {
            "status": "Healthy",
            "time": "2022-11-17T14:54:56.861324",
            "message": "Healthcheck looks good. Content is purposely blank.",
            "content": {
                "some_key": "some_value"
            }
        }
    })


class InfoResponse(Response):
    """
    Represents an HTTP response containing information.
    """
    content: Info

class WhoamiResponse(Response):
    """
    Represents an HTTP response containing Whoami information.
    """
    content: Whoami
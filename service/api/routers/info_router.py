"""
This module defines the info_router API router.
"""
from fastapi import APIRouter, Depends

from service.api.models.http_response_models import InfoResponse
from service.api.models.info import Info
from service.app_setup import get_settings
from service.feature_flags import GLOBAL_SETTINGS
from service.settings import Settings

info_router = APIRouter()


@info_router.get("/info")
async def get_info(settings: Settings = Depends(get_settings)) -> InfoResponse:
    """
    Retrieve information.

    Returns:
        dict: A dictionary containing the message.
    """
    return InfoResponse(status="Healthy",
                        message="Successfully retrieved app info.",
                        content=Info(app_name=settings.app_name,
                                     environment=settings.environment,
                                     settings=GLOBAL_SETTINGS))

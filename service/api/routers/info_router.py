"""
This module defines the info_router API router.
"""
from fastapi import APIRouter, Depends, Request

from service.api.middleware.request_id import RequestIDMiddleware
from service.api.models.http_response_models import InfoResponse
from service.api.models.info import Info
from service.api.models.logger import Logger
from service.app_setup import get_settings
from service.feature_flags import GLOBAL_SETTINGS, LOG_DEBUG
from service.settings import Settings

info_router = APIRouter()
info_logger = Logger(__name__)

@info_router.get("/")
@info_router.get("/info")
async def get_info(request: Request, settings: Settings = Depends(get_settings)) -> InfoResponse:
    """
    Retrieve information.

    Returns:
        dict: A dictionary containing the message.
    """
    request_id = request.headers.get(RequestIDMiddleware.header_name)
    info_logger.debug(f"[{request.method}] Request ID: {request_id}")
    msg = "Successfully retrieved app info."
    info_logger.print_log(message=msg,
                          data=GLOBAL_SETTINGS,
                          request=request,
                          user="N/A",
                          level=LOG_DEBUG,
                          current_request_id=request_id,
                          response_code=200)
    return InfoResponse(status="Healthy",
                        message=msg,
                        content=Info(app_name=settings.app_name,
                                     environment=settings.environment,
                                     settings=GLOBAL_SETTINGS))

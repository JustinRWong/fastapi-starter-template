"""
This module defines the whoami API router, which does a simple GET request to curlmyip.org.
"""
from fastapi import APIRouter, Request

from service.api.controllers.whoami_controller import curlmyip
from service.api.middleware.request_id import RequestIDMiddleware
from service.api.models.http_response_models import WhoamiResponse
from service.api.models.logger import Logger
from service.api.models.whoami import Whoami

whoami_router = APIRouter()
whoami_logger = Logger(__name__)

@whoami_router.get("/")
async def whoami(request: Request) -> WhoamiResponse:
    """
    Retrieves information about the current client and server ip info.

    Args:
        request (Request): The FastAPI request object.

    Returns:
        WhoamiResponse: The response containing the current client/user and server ip info.
    """
    # Get the request id.
    request_id = request.headers.get(RequestIDMiddleware.header_name)
    returned_whoami: Whoami = await curlmyip(request)
    whoami_logger.debug(f"[{request_id}] - Returned content: {returned_whoami}")

    return WhoamiResponse(status="Healthy",
                        message="Successfully returned whoami.",
                        content=returned_whoami)

"""
This module contains the controller for retrieving client information using the curlmyip.org API.
"""
from fastapi import Request

from service.api.middleware.request_id import RequestIDMiddleware
from service.api.models.httpx_async_client import HTTPX_ASYNC_CLIENT
from service.api.models.logger import Logger, timer
from service.api.models.whoami import Whoami
from service.feature_flags import LOG_DEBUG, LOG_WARN

whoami_controller_logger = Logger(__name__)

async def curlmyip(request: Request) -> Whoami:
    """
    Retrieves the client's IP address and other information using the curlmyip.org API.

    Args:
        request (Request): The FastAPI request object.

    Returns:
        Whoami: An instance of the Whoami class containing the client's IP address, access route, headers, and API response.

    """
    # Get the request id.
    request_id = request.headers.get(RequestIDMiddleware.header_name)
    # Get the X-Forwarded-For header value
    x_forwarded_for = request.headers.get("X-Forwarded-For")
    # Extract the IP addresses from the header value
    access_route = x_forwarded_for.split(",") if x_forwarded_for else []

    with timer("Timing GET call to curlmyip.org"):
        response = await HTTPX_ASYNC_CLIENT.get("https://curlmyip.org")
    
    whoami_controller_logger.info(f"[request-id {request_id}] - {response} - {response.status_code} - {response.content}")
    returned_whoami = Whoami(ip=request.client.host,
                                acess_route=access_route,
                                headers=request.headers,
                                curlmyip_response_content=response.content,
                                curlmyip_response_headers=dict(response.headers))
    if response.status_code == 200:
        whoami_controller_logger.debug(
            whoami_controller_logger.print_log(message="Successfully called curlmyip.",
                            data=returned_whoami,
                            request=request,
                            user="N/A",
                            level=LOG_DEBUG,
                            current_request_id=request_id,
                            response_code=response.status_code))
        
    else:
        whoami_controller_logger.debug(
            whoami_controller_logger.print_log(message="Non-200 response when calling curlmyip.",
                                data=returned_whoami,
                                request=request,
                                user="N/A",
                                level=LOG_WARN,
                                current_request_id=request_id,
                                response_code=response.status_code))
    return returned_whoami
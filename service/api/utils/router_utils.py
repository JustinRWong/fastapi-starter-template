"""
Common utiliy functions for multiple routers.
"""
from fastapi import Header, HTTPException

from service.feature_flags import GLOBAL_SETTINGS


async def get_token_headers(service_gateway_access_token: str = Header()):
    '''
    Enforces the SERVICE-GATEWAY-ACCESS-TOKEN in headers for incoming requests.
    '''
    bad_custom_auth = service_gateway_access_token != GLOBAL_SETTINGS.service_gateway_access_token
    if bad_custom_auth:
        raise HTTPException(status_code=401, detail="Headers are invalid or unauthenticated.")

"""
This module contains the FastAPI application setup and configuration.
"""
from fastapi import Depends, FastAPI
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from service.api.middleware.request_id import RequestIDMiddleware
from service.api.models.http_response_models import Response
from service.api.routers.info_router import info_router
from service.api.routers.whoami_router import whoami_router
from service.api.utils.router_utils import get_token_headers
# app_setup loads dotenv variables already.
from service.app_setup import get_settings
from service.feature_flags import GLOBAL_SETTINGS

# Documentation metadata tags
METADATA_TAGS = [
    {
        "name": "healthcheck",
        "description": "Healthcheck. Fetch this endpoint to verify that the service is healthy.",
    },
    {
        "name": "info",
        "description": "Info about settings. Fetch this endpoint to verify settings configuration.",
    },
    {
        "name": "Who Am I",
        "description": "Makes GET request to curlmyip.org to demonstrate using httpx with full e2e flow with testing in fastapi."
    }
]

app = FastAPI(
    title="Fast API Starter Kit",
    description="""
        A Basic Async Fast API App template
    """,
    version="0.0.1",
    contact={
        "name": "Justin Wong",
        "url": "https://joinneon.com",
        "email": "justin@joinneon.com"
    },
    openapi_tags=METADATA_TAGS,
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
)


# CORS middleware
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(RequestIDMiddleware)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    """
    Exception handler for handling RequestValidationError.

    Args:
        request: The request object.
        exc: The exception object.

    Returns:
        The response from the request_validation_exception_handler.
    """
    print(f"OMG! The client sent invalid data!: {exc}")
    return await request_validation_exception_handler(request, exc)

@app.get("/", response_model=Response, tags=["healthcheck"])
def healthcheck():
    """
    Endpoint for healthcheck.

    Returns:
        Response: A response object with status "Healthy".
    """
    return Response(
        status="Healthy",
        message="Healthcheck looks good. Content is purposely blank."
    )


########### Add Flag guarded Features here ###########
if GLOBAL_SETTINGS.info_router_enabled:
    app.include_router(info_router,
                       prefix='/info',
                       tags=["info"],
                       dependencies=[Depends(get_settings), Depends(get_token_headers)],
                       responses={404: {"description": "Not found"}})
if GLOBAL_SETTINGS.whoami_router_enabled:
    app.include_router(whoami_router,
                    prefix='/whoami',
                    tags=["Who Am I"],
                    dependencies=[Depends(get_settings), Depends(get_token_headers)],
                    responses={404: {"description": "Not found"}})
########### End of Flag Guarded Features    ###########

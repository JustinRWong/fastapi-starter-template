from routers.router_utils import *
from datetime import datetime
import time
from fastapi.testclient import TestClient

from settings import Settings
from feature_flags import *
from metadata_tags import METADATA_TAGS
from models.http_response_models import *
from app import app


client = TestClient(app)

# Home page here


def test_get_healthcheck():
    response = client.get("/")
    response_json = response.json()

    assert response.status_code == 200
    assert response_json["status"] == "Healthy"
    assert response_json["message"] == "Healthcheck looks good. Content is purposely blank."


def test_get_healthcheck():
    response = client.get("/info")
    response_json = response.json()

    assert response.status_code == 200
    assert response_json["status"] == "Healthy"
    assert response_json["message"] == "Info looks good."
    assert response_json["content"] == {
        "app_name": "Neon Money Club Fast API Starter Kit",
        "environment": "dev"
    }

########### Add Flag guarded Features here ###########


# if YOUTUBE_TRANSCRIBER_ENABLED:
#     from routers.yttRouter import *
#     app.include_router(yttRouter,
#                        prefix="/ytt",
#                        tags=["ytt"],
#                        dependencies=[
#                            Depends(get_token_headers),
#                            Depends(get_settings)
#                        ],
#                        responses={404: {"description": "Not found"}})

########### End of Flag Guarded Features    ###########

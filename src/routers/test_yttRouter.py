from fastapi.testclient import TestClient
import os

from app import app
from models.http_request_models import *
from models.http_response_models import *
from models.youtube_transcriber import *

client = TestClient(app)


def setup():
    '''
    Set up necessary environment variables and other mocks for tests.
    '''
    os.environ["X-NEON-TOKEN"] = "hello"
    os.environ["CLIENT-ID"] = "WORLD"


def test_post_video():
    setup()
    payload = {"video_id": "93eLj7wPhYI"}
    response = client.post("/ytt/video",
                           json=payload,
                           headers={
                               "X-NEON-TOKEN": "hello",
                               "CLIENT-ID": "WORLD"
                           })
    response_json = response.json()

    assert response.status_code == 200
    assert response_json["status"] == "Healthy"
    assert response_json["message"] == "Transcription processed successfully."
    assert len(response_json["content"]["transcript"]) > 0
    assert response_json["content"]["transcript"][0] == {
        "text": "[Music]",
        "start": 1.97,
        "duration": 10.64
    }

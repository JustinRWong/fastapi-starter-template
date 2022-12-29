from typing import Union, Any, List
from pydantic import BaseModel
from datetime import datetime


class InfoContent(BaseModel):
    app_name: str
    environment: str

    class Config:
        schema_extra = {
            "example": {
                "app_name": "Fast API Sample.",
                "environment": "dev",
                "settings": {}
            }
        }


class TimedWords(BaseModel):
    text: str
    start: float
    duration: float


class YoutubeTranscriptContent(BaseModel):
    video_id: str
    transcript: List[TimedWords]


class Response(BaseModel):
    # Standardize Responses to include a status, time, and response content.
    status: str
    time: datetime = datetime.now()  # default value if not specified
    message: str
    # add additional content types for returned responses
    content: Union[InfoContent, YoutubeTranscriptContent, None]

    class Config:
        schema_extra = {
            "example": {
                "status": "Healthy",
                "time": "2022-11-17T14:54:56.861324",
                "message": "Healthcheck looks good. Content is purposely blank.",
                "content": {
                    "some_key": "some_value"
                }
            }
        }


class InfoResponse(Response):
    content: InfoContent


class YoutubeTranscriptionResponse(Response):
    content: YoutubeTranscriptContent

    class Config:
        schema_extra = {
            "example": {
                "status": "Healthy",
                "time": "2022-12-28T22:56:00.165074",
                "message": "Transcription processed successfully.",
                "content": {
                    "video_id": "93eLj7wPhYI",
                    "transcript": [
                        {
                            "text": "[Music]",
                            "start": 1.97,
                            "duration": 10.64
                        },
                        {
                            "text": "[Music]",
                            "start": 1.97,
                            "duration": 10.64
                        },
                    ]
                }
            }
        }

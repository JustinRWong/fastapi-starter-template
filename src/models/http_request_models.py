from typing import Union
from pydantic import BaseModel
from datetime import datetime


class YoutubeRequest(BaseModel):
    video_id: str

    class Config:
        schema_extra = {
            "example": {
                "video_id": "93eLj7wPhYI",
            }
        }

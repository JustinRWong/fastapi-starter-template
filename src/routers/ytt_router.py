from fastapi import APIRouter, HTTPException, Header

from models.http_request_models import *
from models.http_response_models import *
from models.youtube_transcriber import *

yttRouter = APIRouter()


@yttRouter.post("/video", response_model=YoutubeTranscriptionResponse)
async def transcribe_video(YoutubeRequest: YoutubeRequest):
    youtubeTranscriber = YoutubeTranscriber(YoutubeRequest.video_id)
    content = youtubeTranscriber.get_transcript()
    return YoutubeTranscriptionResponse(
        status="Healthy",
        message="Transcription processed successfully.",
        content=YoutubeTranscriptContent(
            video_id=YoutubeRequest.video_id,
            transcript=content
        )
    )

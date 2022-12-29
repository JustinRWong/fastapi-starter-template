import requests
from youtube_transcript_api import YouTubeTranscriptApi


class YoutubeTranscriber:
    '''
    Youtube Transcriber
    '''
    video_id = None

    def __init__(self, video_id):
        self.video_id = video_id

    def get_transcript(self):
        """Return the source code for the provided URL.

        Args:
            url (string): URL of the page to scrape.

        Returns:
            response (object): HTTP response object from requests_html.
        """

        try:
            transcription = YouTubeTranscriptApi.get_transcript(self.video_id)
            return transcription

        except requests.exceptions.RequestException as e:
            print(e)

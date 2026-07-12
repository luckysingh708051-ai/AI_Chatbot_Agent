import re
from youtube_transcript_api import YouTubeTranscriptApi

def extract_video_id(url):
    match = re.search(r"(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})", url)
    if match:
        return match.group(1)
    return None

def get_transcript(url):
    try:
        video_id = extract_video_id(url)

        if not video_id:
            return None

        transcript = YouTubeTranscriptApi.fetch(video_id)

        text = " ".join([item.text for item in transcript])

        return text

    except Exception as e:
        return None
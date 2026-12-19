
from youtube_transcript_api import YouTubeTranscriptApi


def extract_transcript(video_id):

    api = YouTubeTranscriptApi()

    # Get all available subtitle tracks
    transcript_list = api.list(video_id)

    available_tracks = list(transcript_list)

    if not available_tracks:
        raise Exception("No subtitles available for this video.")

    # Prefer manually created captions over auto-generated captions
    available_tracks.sort(
        key=lambda track: track.is_generated
    )

    selected_transcript = available_tracks[0]

    print(
        "Selected subtitle language:",
        selected_transcript.language,
        selected_transcript.language_code
    )

    # Fetch captions in their original language
    transcript = selected_transcript.fetch()

    transcript_data = []

    for snippet in transcript:

        transcript_data.append({
            "text": snippet.text,
            "start": snippet.start,
            "duration": snippet.duration
        })

    return transcript_data

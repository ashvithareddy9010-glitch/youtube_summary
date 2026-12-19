
from modules.transcript_extractor import extract_transcript

video_id = "r2pEEkaFq8U"

transcript = extract_transcript(video_id)

for item in transcript[:10]:
    print(item)

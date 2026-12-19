
def format_timestamp(seconds):

    minutes = int(seconds // 60)
    seconds = int(seconds % 60)

    return f"{minutes:02d}:{seconds:02d}"


def generate_timestamps(chunks, summaries):

    timestamp_data = []

    for i, chunk in enumerate(chunks):

        timestamp_data.append({
            "summary": summaries[i],
            "start": chunk["start"],
            "timestamp": format_timestamp(chunk["start"])
        })

    return timestamp_data

def generate_youtube_link(video_id, seconds):

    return f"https://www.youtube.com/watch?v={video_id}&t={int(seconds)}s"


def create_chunks(
    transcript_data,
    target_chunks=5,
    min_chunk_seconds=15,
    max_chunk_seconds=120
):
    if not transcript_data:
        return []

    # Calculate total video duration
    total_duration = max(
        item["start"] + item["duration"]
        for item in transcript_data
    )

    # Dynamically calculate chunk duration
    chunk_duration = total_duration / target_chunks

    chunk_duration = max(min_chunk_seconds, chunk_duration)
    chunk_duration = min(max_chunk_seconds, chunk_duration)

    chunks = []
    current_chunk = []
    chunk_start = transcript_data[0]["start"]

    for item in transcript_data:

        # Start a new chunk when the time limit is reached
        if (
            current_chunk
            and item["start"] >= chunk_start + chunk_duration
        ):
            chunks.append({
                "text": " ".join(current_chunk),
                "start": chunk_start,
                "end": chunk_end
            })

            current_chunk = []
            chunk_start = item["start"]

        current_chunk.append(item["text"])

        chunk_end = max(
            chunk_start,
            item["start"] + item["duration"]
        )

    # Add remaining transcript
    if current_chunk:
        chunks.append({
            "text": " ".join(current_chunk),
            "start": chunk_start,
            "end": chunk_end
        })

    return chunks

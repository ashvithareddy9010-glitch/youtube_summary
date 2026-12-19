def clean_transcript(transcript_data):

    cleaned_transcript = []

    for item in transcript_data:

        text = item["text"].strip()

        if not text or text.lower() in ["[music]", "[applause]", "[laughter]"]:
            continue

        cleaned_transcript.append({
            "text": text,
            "start": item["start"],
            "duration": item["duration"]
        })

    return cleaned_transcript
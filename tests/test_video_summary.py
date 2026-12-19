
from modules.timestamp_generator import (
    generate_timestamps,
    generate_youtube_link
)
from modules.keypoints import extract_keypoints
from modules.transcript_extractor import extract_transcript
from modules.transcript_cleaner import clean_transcript
from modules.text_chunker import create_chunks
from modules.summarizer import summarize_text, combine_summaries

video_id = "r2pEEkaFq8U"

# 1. Extract transcript
transcript = extract_transcript(video_id)
print("Transcript extracted successfully!")

# 2. Clean transcript
cleaned_transcript = clean_transcript(transcript)

# 3. Create timestamp-based chunks
chunks = create_chunks(cleaned_transcript)
print("Total chunks:", len(chunks))

# 4. MAP: Summarize individual chunks
summaries = []

for i, chunk in enumerate(chunks):
    print(f"\nSummarizing chunk {i + 1}...")
    summary = summarize_text(chunk["text"])
    summaries.append(summary)

# 5. REDUCE: Combine summaries
print("\nCombining all chunk summaries...")

final_summary = combine_summaries(summaries)

print("\n========== FINAL VIDEO SUMMARY ==========")
print(final_summary)

# 6. Extract key points
keypoints = extract_keypoints(final_summary)

print("\n========== IMPORTANT KEY POINTS ==========")
print(keypoints)

# 7. Generate timestamps
timestamp_data = generate_timestamps(chunks, summaries)

print("\n========== VIDEO TIMESTAMPS ==========")

for item in timestamp_data:
    print(f"[{item['timestamp']}] {item['summary']}")

# 8. Generate clickable YouTube links
print("\n========== CLICKABLE VIDEO LINKS ==========")

for item in timestamp_data:
    link = generate_youtube_link(video_id, item["start"])
    print(f"{item['timestamp']} - {link}")

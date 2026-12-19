
from modules.transcript_extractor import extract_transcript
from modules.transcript_cleaner import clean_transcript
from modules.text_chunker import create_chunks

# Your YouTube video ID
video_id = "r2pEEkaFq8U"

# Step 1: Extract transcript
transcript = extract_transcript(video_id)

print("Original Transcript Entries:", len(transcript))

# Step 2: Clean transcript
cleaned_transcript = clean_transcript(transcript)

print("Cleaned Transcript Entries:", len(cleaned_transcript))

# Step 3: Create chunks
chunks = create_chunks(cleaned_transcript, chunk_size=100)

print("Total Chunks:", len(chunks))

# Display the chunks
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print("Text:", chunk["text"])
    print("Start:", chunk["start"])
    print("End:", chunk["end"])

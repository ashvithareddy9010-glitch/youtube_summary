
from modules.text_chunker import create_chunks

# Sample transcript
sample_transcript = [
    {"text": "Hello everyone welcome to my video.", "start": 0.0, "duration": 3.0},
    {"text": "Today we are learning Python programming.", "start": 3.0, "duration": 4.0},
    {"text": "Python is a beginner friendly language.", "start": 7.0, "duration": 3.0},
    {"text": "Let's start learning coding.", "start": 10.0, "duration": 3.0}
]

# Create small chunks for testing
chunks = create_chunks(sample_transcript, chunk_size=10)

print("Total Chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print("Text:", chunk["text"])
    print("Start:", chunk["start"])
    print("End:", chunk["end"])

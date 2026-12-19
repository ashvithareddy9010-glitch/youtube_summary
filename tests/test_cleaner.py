
from modules.transcript_cleaner import clean_transcript

# Sample transcript data
sample_transcript = [
    {"text": "[Music]", "start": 0.2, "duration": 3.0},
    {"text": "  Hello everyone!  ", "start": 3.2, "duration": 2.5},
    {"text": "", "start": 5.7, "duration": 1.0},
    {"text": "[Applause]", "start": 6.7, "duration": 2.0},
    {"text": "Welcome to my video.", "start": 8.7, "duration": 3.0}
]

cleaned_data = clean_transcript(sample_transcript)

print("Cleaned Transcript:")

for item in cleaned_data:
    print(item)


from modules.transcript_extractor import extract_transcript
from modules.transcript_cleaner import clean_transcript
from modules.text_chunker import create_chunks
from modules.rag_engine import store_chunks, search_chunks

video_id = "r2pEEkaFq8U"

# Extract and clean transcript
transcript = extract_transcript(video_id)
cleaned_transcript = clean_transcript(transcript)

# Create chunks
chunks = create_chunks(cleaned_transcript)
print("Total chunks:", len(chunks))

# Store chunks in ChromaDB
store_chunks(chunks)

# Search using a question
question = "Why does Karen want red shoes?"
results = search_chunks(question)

print("\n===== RELEVANT TRANSCRIPT SECTIONS =====")

for document, metadata in zip(
    results["documents"][0],
    results["metadatas"][0]
):
    print("\nText:", document)
    print("Start time:", metadata["start"])


from modules.transcript_extractor import extract_transcript
from modules.transcript_cleaner import clean_transcript
from modules.text_chunker import create_chunks
from modules.rag_engine import store_chunks
from modules.chatbot import answer_question

video_id = "r2pEEkaFq8U"

# Extract transcript
transcript = extract_transcript(video_id)

# Clean transcript
cleaned_transcript = clean_transcript(transcript)

# Create chunks
chunks = create_chunks(cleaned_transcript)

# Store chunks in ChromaDB
store_chunks(chunks)

# Ask a question
question = "What does Karen want?"

print("\nQuestion:", question)

# Generate chatbot answer
answer = answer_question(question)

print("\n===== CHATBOT ANSWER =====")
print(answer)

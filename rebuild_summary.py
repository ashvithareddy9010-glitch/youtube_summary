
from modules.rag_engine import get_collection
from modules.summarizer import combine_summaries, extract_summary_points    
from modules.chat_history import get_video_results, save_video_results

CHAT_ID = "30390af6-c99a-4d96-9c4b-4d2824d68522"

print("Loading saved transcript chunks...")

collection = get_collection(CHAT_ID)

result = collection.get(include=["documents", "metadatas"])

documents = result["documents"]
print("\nChecking original transcript chunks:")

for i, document in enumerate(documents, start=1):
    print(f"\nCHUNK {i}:")
    print(document)

if not documents:
    raise ValueError("No transcript chunks found.")

print(f"Found {len(documents)} transcript chunks.")

# Sort chunks by their original timestamp
chunks = sorted(
    zip(documents, result["metadatas"]),
    key=lambda item: item[1].get("start", 0)
)

print("\nPreparing original transcript sections...")

summaries = [document for document, metadata in chunks]

# Generate separate detailed summaries from original transcript chunks
print("\nGenerating complete detailed summary...")

detailed_summary = combine_summaries(summaries)

# Generate short summary points
print("\nGenerating summary points...")

summary_points = extract_summary_points(detailed_summary)

# Get existing video details
old_results = get_video_results(CHAT_ID)

if not old_results:
    raise ValueError("Existing video details not found.")

# Save updated results
save_video_results(
    CHAT_ID,
    old_results["video_id"],
    detailed_summary,
    summary_points,
    old_results["timestamps"]
)

print("\n================================")
print("SUMMARY REBUILT SUCCESSFULLY!")
print("================================")

print("\nDETAILED SUMMARY:\n")
print(detailed_summary)

print("\nSUMMARY POINTS:\n")
print(summary_points)

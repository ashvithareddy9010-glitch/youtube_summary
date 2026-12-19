
import os
import chromadb
import ollama

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE_DIR = os.path.join(BASE_DIR, "database")
CHROMA_PATH = os.path.join(DATABASE_DIR, "chroma")

os.makedirs(CHROMA_PATH, exist_ok=True)

client = chromadb.PersistentClient(path=CHROMA_PATH)


def get_collection(chat_id):

    collection_name = "youtube_" + chat_id.replace("-", "")

    return client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )


def generate_embedding(text):

    response = ollama.embeddings(
        model="nomic-embed-text",
        prompt=text
    )

    return response["embedding"]


def store_chunks(chunks, chat_id):

    if not chunks:
        raise ValueError("No transcript chunks to store.")

    collection_name = "youtube_" + chat_id.replace("-", "")

    try:
        client.delete_collection(name=collection_name)
    except Exception:
        pass

    collection = client.create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for i, chunk in enumerate(chunks):

        ids.append(str(i))
        documents.append(chunk["text"])

        embeddings.append(
            generate_embedding(chunk["text"])
        )

        metadatas.append({
            "start": chunk["start"],
            "end": chunk["end"]
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("Transcript stored successfully!")


def search_chunks(question, chat_id, top_k=8):

    collection = get_collection(chat_id)

    count = collection.count()

    if count == 0:
        return {
            "documents": [[]],
            "metadatas": [[]]
        }

    question_embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, count),
        include=["documents", "metadatas", "distances"]
    )

    return results

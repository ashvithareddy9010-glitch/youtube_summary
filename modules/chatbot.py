
import ollama

from modules.rag_engine import search_chunks
from modules.chat_history import get_video_results


MODEL_NAME = "qwen2.5:3b"


def answer_question(question, chat_id):

    if not question or not question.strip():
        raise ValueError("Please enter a question.")

    if not chat_id:
        raise ValueError("No active chat selected.")

    # GET SAVED VIDEO SUMMARY

    video_results = get_video_results(chat_id)

    if not video_results:
        return "Please process a YouTube video in this chat first."

    video_summary = video_results["summary"]

    # RETRIEVE RELEVANT TRANSCRIPT CHUNKS

    results = search_chunks(
        question,
        chat_id,
        top_k=8
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    # PREPARE TRANSCRIPT CONTEXT

    context_parts = []

    for document, metadata in zip(documents, metadatas):

        start = int(metadata.get("start", 0))

        timestamp = f"{start // 60:02d}:{start % 60:02d}"

        context_parts.append(
            f"[{timestamp}] {document}"
        )

    context = "\n\n".join(context_parts)

    # AI PROMPT

    prompt = f"""
You are an intelligent and friendly YouTube video assistant.

You have access to the overall video summary and relevant
transcript sections.

Use both sources to understand the video and answer questions.

INSTRUCTIONS:

1. Always answer in simple, natural English.
2. Understand spelling mistakes and informal questions.
3. Answer questions about the overall video using its summary.
4. Answer specific questions using the transcript.
5. If asked for the motto, theme, purpose, objective or
   main message, explain the central idea of the video.
6. If asked what the video is about, give an overall explanation.
7. Never interpret a word as an unrelated topic without context.
8. Do not invent information.
9. Include timestamps when useful.
10. If information is unavailable, clearly say so.
11. Keep answers conversational and relevant.

OVERALL VIDEO SUMMARY:

{video_summary}

RELEVANT VIDEO TRANSCRIPT:

{context}

USER QUESTION:

{question}

ANSWER:
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0,
            "num_predict": 400
        }
    )

    return response["message"]["content"].strip()

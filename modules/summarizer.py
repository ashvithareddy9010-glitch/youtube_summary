
import ollama

MODEL_NAME = "qwen2.5:3b"


# 1. SUMMARIZE A TRANSCRIPT CHUNK

def summarize_text(text):

    if not text or not text.strip():
        raise ValueError("No transcript text provided.")

    prompt = f"""
You are a factual YouTube transcript summarizer.

Summarize ONLY the information present in this transcript.

STRICT RULES:
1. Use only facts explicitly stated.
2. Preserve names exactly as spoken.
3. Never invent names, relationships or events.
4. Do not guess who is speaking.
5. Do not mix different conversations.
6. Preserve important actions, numbers and prices.
7. If identity is unclear, say "the other person".
8. Use simple English.
9. Keep the original order.
10. Maximum 180 words.

ORIGINAL TRANSCRIPT:
{text}

FACTUAL SUMMARY:
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        options={
            "temperature": 0,
            "num_predict": 300
        }
    )

    return response["message"]["content"].strip()


# 2. CREATE SEPARATE DETAILED CONVERSATION SECTIONS

def combine_summaries(summaries):

    if not summaries:
        raise ValueError("No transcript chunks available.")

    final_sections = []

    for i, transcript in enumerate(summaries, start=1):

        prompt = f"""
You are a factual transcript summarizer.

Summarize ONLY this conversation.

IMPORTANT RULES:
1. Use ONLY facts explicitly stated in the transcript.
2. Never invent names, relationships or events.
3. Do not guess who is speaking.
4. Keep names exactly as spoken.
5. Do not change who is visiting whom.
6. Do not combine characters from different conversations.
7. Preserve prices, numbers and important details accurately.
8. If a speaker's identity is unclear, say "the other person".
9. Do not add an introduction or conclusion.
10. Write in simple English.
11. Write 100 to 180 words maximum.
12. Include only information supported by the transcript.
13. Preserve the original sequence of events.

ORIGINAL TRANSCRIPT:
{transcript}

FACTUAL SUMMARY:
"""

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            options={
                "temperature": 0,
                "num_predict": 300
            }
        )

        section = response["message"]["content"].strip()

        final_sections.append(
            f"## Conversation {i}\n\n{section}"
        )

    return "\n\n".join(final_sections)


# 3. EXTRACT UNIQUE SUMMARY POINTS

def extract_summary_points(summary):

    if not summary or not summary.strip():
        raise ValueError("No summary provided.")

    prompt = f"""
You are extracting important facts from a video summary.

Create 10 to 15 unique points.

STRICT RULES:
1. Use ONLY information from the supplied summary.
2. Cover all conversation sections.
3. Follow the original order.
4. Each point must contain different information.
5. Do not repeat the same event.
6. Preserve character names exactly.
7. Never add new names or events.
8. Do not guess relationships.
9. Use simple English.
10. Keep each point short.
11. Return only a numbered list.

DETAILED VIDEO SUMMARY:
{summary}

UNIQUE SUMMARY POINTS:
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        options={
            "temperature": 0,
            "num_predict": 500
        }
    )

    return response["message"]["content"].strip()

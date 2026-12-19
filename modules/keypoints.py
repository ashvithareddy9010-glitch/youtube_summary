
import ollama


def extract_keypoints(summary):

    if not summary.strip():
        raise ValueError("No summary provided.")

    prompt = f"""
You are an expert video analyzer.

Read the following video summary and extract
5 to 10 important key points.

Instructions:
- Always write in English.
- Arrange points in chronological order.
- Include important events, facts and concepts.
- Use simple and clear sentences.
- Avoid repetition.
- Do not invent information.

Video Summary:
{summary}

Important Key Points:
"""

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={
            "temperature": 0,
            "num_predict": 400
        }
    )

    return response["message"]["content"].strip()

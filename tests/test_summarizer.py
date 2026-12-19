
from modules.summarizer import summarize_text

# Sample story transcript
sample_text = """
A girl named Karen loves dancing.
One day, her grandmother asks her to stop dancing
and go to the hospital.
Karen refuses because she wants to continue dancing.
Later, she realizes that her grandmother needs help.
She goes home and helps her family.
"""

# Generate summary
summary = summarize_text(sample_text)

print("\nAI GENERATED SUMMARY:")
print(summary)


from modules.url_processor import extract_video_id

# Test 1: Normal YouTube URL
url1 = "https://www.youtube.com/watch?v=abc123xyz"

# Test 2: Short YouTube URL
url2 = "https://youtu.be/abc123xyz"

# Test 3: Invalid URL
url3 = "https://www.google.com"

print("Test 1:", extract_video_id(url1))
print("Test 2:", extract_video_id(url2))
print("Test 3:", extract_video_id(url3))

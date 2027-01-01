
# YouTube Video Summarizer & AI Chatbot

An AI-powered application that summarizes YouTube videos and allows users to ask questions about video content using Retrieval-Augmented Generation (RAG).

## Features

- Extracts available YouTube video transcripts.
- Cleans and divides transcripts into smaller chunks.
- Generates detailed summaries using an AI language model.
- Extracts important key points.
- Generates timestamps with direct YouTube links.
- Allows users to ask questions about video content.
- Uses vector search to retrieve relevant transcript sections.
- Maintains separate chat histories for different videos.

## Tech Stack

- Python
- Streamlit
- Ollama
- Qwen 2.5 3B
- ChromaDB
- Nomic Embeddings
- YouTube Transcript API
- SQLite

## Project Structure

```text
youtube_summary/
├── app.py
├── modules/
├── database/
├── tests/
├── assets/
├── utils/
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project:

   ```bash
   cd youtube_summary
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Install Ollama and download the required models:

   ```bash
   ollama pull qwen2.5:3b
   ollama pull nomic-embed-text
   ```

6. Run the application:

   ```bash
   streamlit run app.py
   ```

## Note

The current AI implementation uses locally hosted Ollama models. Cloud deployment requires an accessible AI inference service.

## Author

Madhu Sri Ashvitha Gujjula 

## 📸 Project Screenshots

### 1. Application Interface
![Application Interface](Screenshot%202027-01-01%20204021.png)

### 2. Project Output
![Project Output](Screenshot%202027-01-01%20204411.png)

### 3. Summary and Key Points
![Summary and Key Points](Screenshot%202027-01-01%20204438.png)

### 4. Interactive Chat
![Interactive Chat](Screenshot%202027-01-01%20204501.png)

### 5. Additional Application View
![Application View](Screenshot%202027-01-01%20204519.png)


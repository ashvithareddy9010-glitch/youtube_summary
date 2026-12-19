
import streamlit as st

from modules.url_processor import extract_video_id
from modules.transcript_extractor import extract_transcript
from modules.transcript_cleaner import clean_transcript
from modules.text_chunker import create_chunks

from modules.summarizer import (
    summarize_text,
    combine_summaries
)

from modules.keypoints import extract_keypoints

from modules.timestamp_generator import (
    generate_timestamps,
    generate_youtube_link
)

from modules.rag_engine import store_chunks
from modules.chatbot import answer_question

from modules.chat_history import (
    init_db,
    create_chat,
    get_chats,
    get_messages,
    save_message,
    save_video_results,
    get_video_results,
    update_video_url,
    update_chat_title,
    delete_chat
)


# INITIALIZE DATABASE

init_db()


# PAGE CONFIGURATION

st.set_page_config(
    page_title="YouTube AI Summarizer",
    page_icon="🎥",
    layout="wide"
)


# SESSION STATE

if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = None


# SIDEBAR

with st.sidebar:

    st.title("💬 YouTube AI")

    if st.button("➕ New Chat", use_container_width=True):

        new_chat_id = create_chat()

        st.session_state.active_chat_id = new_chat_id

        st.rerun()

    st.divider()

    st.subheader("📚 Chat History")

    chats = get_chats()

    if not chats:

        st.caption("No previous chats yet.")

    else:

        for chat in chats:

            chat_id = chat[0]
            title = chat[1]

            col1, col2 = st.columns([5, 1])

            with col1:

                if st.button(
                    title,
                    key=f"open_{chat_id}",
                    use_container_width=True
                ):

                    st.session_state.active_chat_id = chat_id
                    st.rerun()

            with col2:

                if st.button(
                    "🗑️",
                    key=f"delete_{chat_id}"
                ):

                    delete_chat(chat_id)

                    if st.session_state.active_chat_id == chat_id:
                        st.session_state.active_chat_id = None

                    st.rerun()


# CREATE FIRST CHAT AUTOMATICALLY

if st.session_state.active_chat_id is None:

    new_chat_id = create_chat()

    st.session_state.active_chat_id = new_chat_id

    st.rerun()


chat_id = st.session_state.active_chat_id


# MAIN PAGE

st.title("🎥 YouTube AI Summarizer")

st.write(
    "Summarize YouTube videos, explore key points "
    "and chat with your video using AI."
)

st.divider()


# VIDEO INPUT

st.subheader("📺 Add a YouTube Video")

youtube_url = st.text_input(
    "Paste YouTube video URL",
    placeholder="https://www.youtube.com/watch?v=..."
)

if st.button("🚀 Generate Summary", type="primary"):

    if not youtube_url.strip():

        st.warning("Please enter a YouTube URL.")

    else:

        try:

            progress = st.progress(0)
            status = st.empty()

            status.info("Validating YouTube URL...")

            video_id = extract_video_id(youtube_url)

            if not video_id:
                raise ValueError("Invalid YouTube URL.")

            progress.progress(10)

            status.info("Extracting transcript...")

            transcript = extract_transcript(video_id)

            if not transcript:
                raise ValueError("No transcript available.")

            progress.progress(20)

            status.info("Cleaning transcript...")

            cleaned_transcript = clean_transcript(transcript)

            if not cleaned_transcript:
                raise ValueError("No usable transcript found.")

            progress.progress(25)

            status.info("Creating transcript chunks...")

            chunks = create_chunks(
                cleaned_transcript,
                target_chunks=12,
                min_chunk_seconds=300,
                max_chunk_seconds=600
            )

            if not chunks:
                raise ValueError("Could not create transcript chunks.")

            summaries = []

            for i, chunk in enumerate(chunks):

                status.info(
                    f"Summarizing chunk {i + 1}/{len(chunks)}..."
                )

                summary = summarize_text(chunk["text"])

                summaries.append(summary)

                progress.progress(
                    30 + int(((i + 1) / len(chunks)) * 45)
                )

            status.info("Generating final summary...")

            final_summary = combine_summaries(summaries)

            keypoints = extract_keypoints(final_summary)

            timestamps = generate_timestamps(
                chunks,
                summaries
            )

            progress.progress(85)

            status.info("Saving video knowledge...")

            store_chunks(chunks, chat_id)

            update_video_url(chat_id, youtube_url)

            save_video_results(
                chat_id,
                video_id,
                final_summary,
                keypoints,
                timestamps
            )

            progress.progress(100)

            status.success("Video processed successfully!")

            st.rerun()

        except Exception as e:

            st.error(f"Processing error: {e}")


# LOAD SAVED VIDEO RESULTS

video_results = get_video_results(chat_id)


if video_results:

    st.divider()

    st.subheader("📄 Video Summary")

    st.write(video_results["summary"])

    st.divider()

    st.subheader("🔑 Important Key Points")

    st.write(video_results["keypoints"])

    st.divider()

    st.subheader("⏱️ Video Timestamps")

    for item in video_results["timestamps"]:

        link = generate_youtube_link(
            video_results["video_id"],
            item["start"]
        )

        st.markdown(
            f"[▶ {item['timestamp']} - {item['summary']}]({link})"
        )


# CHAT INTERFACE

st.divider()

st.subheader("💬 Chat with Your Video")

if not video_results:

    st.info("Process a YouTube video in this chat before asking questions.")

# DISPLAY PREVIOUS MESSAGES

messages = get_messages(chat_id)

for role, content, created_at in messages:

    with st.chat_message(role):

        st.write(content)


# CHAT INPUT

question = st.chat_input("Ask anything about your video...")

if question:

    if not video_results:

        st.warning("Please process a video before chatting.")

    else:

        save_message(chat_id, "user", question)

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:

                    answer = answer_question(
                        question,
                        chat_id
                    )

                    st.write(answer)

                    save_message(
                        chat_id,
                        "assistant",
                        answer
                    )

                    # SET CHAT TITLE FROM FIRST QUESTION

                    if len(messages) == 0:

                        update_chat_title(
                            chat_id,
                            question[:35]
                        )

                except Exception as e:

                    st.error(f"Chatbot error: {e}")

    st.rerun()

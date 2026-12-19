
import streamlit as st

from modules.chat_history import (
    create_chat,
    get_chats,
    delete_chat
)


def initialize_chat_state():

    if "active_chat_id" not in st.session_state:
        st.session_state.active_chat_id = None

    if "chat_list" not in st.session_state:
        st.session_state.chat_list = get_chats()


def render_sidebar():

    initialize_chat_state()

    with st.sidebar:

        st.title("💬 YouTube AI")

        # NEW CHAT BUTTON

        if st.button("➕ New Chat", use_container_width=True):

            chat_id = create_chat()

            st.session_state.active_chat_id = chat_id

            st.session_state.chat_list = get_chats()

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
                        key=f"chat_{chat_id}",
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

                        st.session_state.chat_list = get_chats()

                        st.rerun()

import streamlit as st

from utils.vector_db import (
    load_faiss_index,
    search_chunks
)

from utils.groq_helper import (
    answer_question
)

# ---------------------------------------
# Page Configuration
# ---------------------------------------

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="💬",
    layout="wide"
)

st.title("💬 AI PDF Chatbot")

# ---------------------------------------
# Check PDF
# ---------------------------------------

if "pdf_hash" not in st.session_state:

    st.warning("Please upload and process a PDF first.")

    st.stop()

# ---------------------------------------
# Load FAISS Index
# ---------------------------------------

@st.cache_resource
def load_vector_database(pdf_hash):

    return load_faiss_index(pdf_hash)

index, chunks = load_vector_database(
    st.session_state["pdf_hash"]
)

if index is None:

    st.error("Vector database not found.")

    st.stop()

# ---------------------------------------
# Chat History
# ---------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []

# ---------------------------------------
# Sidebar
# ---------------------------------------

with st.sidebar:

    st.header("Chat Options")

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()

# ---------------------------------------
# Display Chat History
# ---------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ---------------------------------------
# User Question
# ---------------------------------------

question = st.chat_input(
    "Ask anything from your PDF..."
)

if question:

    # Show user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    # ---------------------------------------
    # Search PDF
    # ---------------------------------------

    with st.spinner("Searching lecture notes..."):

        context = search_chunks(
            question,
            index,
            chunks,
            top_k=3
        )

    # ---------------------------------------
    # Ask Groq
    # ---------------------------------------

    with st.spinner("Thinking..."):

        answer = answer_question(
            question,
            context
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # ---------------------------------------
    # Display Answer
    # ---------------------------------------

    with st.chat_message("assistant"):

        st.markdown(answer)

        with st.expander("📄 Source Context"):

            for i, chunk in enumerate(context, start=1):

                st.markdown(f"### Chunk {i}")

                st.write(chunk)

                st.divider()
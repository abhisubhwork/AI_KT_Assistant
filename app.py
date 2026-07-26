import streamlit as st

from utils.file_manager import (
    ensure_directories,
    save_uploaded_file,
    calculate_file_hash
)

from utils.pdf_reader import extract_text
from utils.text_splitter import split_text
from utils.vector_db import get_or_create_index

# ---------------------------------------
# Initial Setup
# ---------------------------------------

ensure_directories()

st.set_page_config(
    page_title="AI KT Assistant",
    page_icon="📘",
    layout="wide"
)

st.title("📘 AI KT Assistant")

st.write(
    "Upload a lecture PDF to begin."
)

# ---------------------------------------
# Upload PDF
# ---------------------------------------

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

# ---------------------------------------
# Process PDF
# ---------------------------------------

if uploaded_file:

    if st.button("📖 Process PDF"):

        with st.spinner("Processing PDF..."):

            # Save PDF
            pdf_path = save_uploaded_file(uploaded_file)

            # Generate unique hash
            file_hash = calculate_file_hash(uploaded_file)

            # Extract PDF text
            text = extract_text(pdf_path)

            if not text.strip():

                st.error("No text could be extracted from this PDF.")

                st.stop()

            # Split into chunks
            chunks = split_text(
                text,
                chunk_size=1000,
                overlap=200
            )

            # Create or Load FAISS Index
            index, stored_chunks = get_or_create_index(
                file_hash,
                chunks
            )

            # Save everything in session
            st.session_state["pdf_hash"] = file_hash
            st.session_state["pdf_name"] = uploaded_file.name
            st.session_state["pdf_text"] = text
            st.session_state["pdf_chunks"] = stored_chunks
            st.session_state["vector_index"] = index

        st.success("✅ PDF processed successfully!")

# ---------------------------------------
# Current PDF Information
# ---------------------------------------

if "pdf_name" in st.session_state:

    st.divider()

    st.success(
        f"📄 Current PDF: {st.session_state['pdf_name']}"
    )

    st.info(
        "Use the left sidebar to access:\n\n"
        "• 📚 Summary\n"
        "• 🛣️ Learning Path\n"
        "• ❓ MCQ Generator\n"
        "• 💬 Chatbot"
    )

    st.write("### PDF Statistics")

    col1, col2 = st.columns(2)

    col1.metric(
        "Characters",
        len(st.session_state["pdf_text"])
    )

    col2.metric(
        "Chunks",
        len(st.session_state["pdf_chunks"])
    )
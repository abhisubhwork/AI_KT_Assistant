import streamlit as st
from urllib.parse import quote_plus

from utils.groq_helper import generate_learning_path

st.set_page_config(
    page_title="Learning Path",
    page_icon="🛣️",
    layout="wide"
)

st.title("🛣️ AI Learning Path")

if "pdf_text" not in st.session_state:

    st.warning("Please upload and process a PDF first.")

    st.stop()


if st.button("🚀 Generate Learning Path"):

    with st.spinner("Generating Learning Path..."):

        learning_path = generate_learning_path(
            st.session_state["pdf_text"]
        )

    st.session_state["learning_path"] = learning_path


if "learning_path" in st.session_state:

    st.markdown(st.session_state["learning_path"])

    st.divider()

    st.subheader("📚 Quick Learning Resources")

    search_term = st.session_state.get(
        "pdf_name",
        "Programming"
    ).replace(".pdf", "")

    encoded = quote_plus(search_term)

    youtube = (
        f"https://www.youtube.com/results?search_query={encoded}"
    )

    udemy = (
        f"https://www.udemy.com/courses/search/?q={encoded}"
    )

    google = (
        f"https://www.google.com/search?q={encoded}"
    )

    st.markdown(f"▶ **YouTube:** {youtube}")

    st.markdown(f"▶ **Udemy:** {udemy}")

    st.markdown(f"▶ **Google:** {google}")
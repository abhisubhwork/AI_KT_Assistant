import streamlit as st

from utils.groq_helper import generate_summary
from utils.cache_manager import (
    save_summary,
    load_summary
)

st.title("📚 AI Summary")

if "pdf_text" not in st.session_state:

    st.warning(
        "Please upload a PDF first."
    )

    st.stop()

if st.button("Generate Summary"):

    cached_summary = load_summary(
        st.session_state["pdf_hash"]
    )

    if cached_summary:

        summary = cached_summary

        st.success(
            "Loaded summary from cache."
        )

    else:

        with st.spinner(
            "Generating Summary..."
        ):

            summary = generate_summary(
                st.session_state["pdf_text"]
            )

        save_summary(
            st.session_state["pdf_hash"],
            summary
        )

    st.session_state["summary"] = summary

if "summary" in st.session_state:

    st.markdown(
        st.session_state["summary"]
    )
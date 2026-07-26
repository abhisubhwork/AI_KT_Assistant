import fitz
import streamlit as st


@st.cache_data
def extract_text(pdf_path):
    """
    Extract text from PDF
    """

    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    doc.close()

    return text
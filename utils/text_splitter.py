"""
utils/text_splitter.py

This module splits large PDF text into smaller chunks.

The chunks are later used for:
- AI Summary
- Learning Path
- MCQ Generator
- Chatbot (RAG)

Author: AI_KT_ASSISTANT
"""

from typing import List


def clean_text(text: str) -> str:
    """
    Clean extracted PDF text.

    Removes:
    - Extra spaces
    - Multiple blank lines
    - Tabs
    """

    if not text:
        return ""

    # Replace tabs with spaces
    text = text.replace("\t", " ")

    # Remove extra spaces
    while "  " in text:
        text = text.replace("  ", " ")

    # Remove repeated blank lines
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")

    return text.strip()


def split_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200
) -> List[str]:
    """
    Split text into overlapping chunks.

    Parameters
    ----------
    text : str
        Full PDF text.

    chunk_size : int
        Maximum characters in one chunk.

    overlap : int
        Number of characters shared
        between consecutive chunks.

    Returns
    -------
    List[str]
        List of text chunks.
    """

    text = clean_text(text)

    if not text:
        return []

    chunks = []

    start = 0
    text_length = len(text)

    while start < text_length:

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def get_chunk_count(chunks: List[str]) -> int:
    """
    Return number of chunks.
    """

    return len(chunks)


def preview_chunks(
    chunks: List[str],
    preview_length: int = 120
) -> List[str]:
    """
    Return shortened preview of chunks.

    Useful for debugging.
    """

    previews = []

    for chunk in chunks:

        previews.append(
            chunk[:preview_length] + "..."
        )

    return previews


if __name__ == "__main__":

    sample_text = """
    Artificial Intelligence is transforming education.

    Machine Learning is a subset of AI.

    Deep Learning is a subset of Machine Learning.

    Neural Networks are inspired by the human brain.

    """ * 80

    chunks = split_text(sample_text)

    print("Total Chunks:", get_chunk_count(chunks))

    print()

    for i, chunk in enumerate(preview_chunks(chunks), start=1):

        print(f"Chunk {i}")

        print(chunk)

        print("-" * 50)
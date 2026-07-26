"""
utils/vector_db.py

Vector database helper using FAISS.

Responsibilities:
- Create embeddings
- Build FAISS index
- Save index
- Load index
- Search similar chunks

Author: AI_KT_ASSISTANT
"""

import os
import pickle

import faiss
from sentence_transformers import SentenceTransformer

# ----------------------------------------------------
# Global Model (Loaded Only Once)
# ----------------------------------------------------

MODEL_NAME = "all-MiniLM-L6-v2"

embedding_model = SentenceTransformer(MODEL_NAME)

VECTOR_FOLDER = "vectors"

os.makedirs(VECTOR_FOLDER, exist_ok=True)


# ----------------------------------------------------
# Create Embeddings
# ----------------------------------------------------

def create_embeddings(chunks):
    """
    Convert text chunks into embeddings.

    Parameters
    ----------
    chunks : List[str]

    Returns
    -------
    numpy.ndarray
    """

    embeddings = embedding_model.encode(
        chunks,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings


# ----------------------------------------------------
# Build FAISS Index
# ----------------------------------------------------

def build_faiss_index(chunks, pdf_hash):
    """
    Build FAISS index and save it.
    """

    embeddings = create_embeddings(chunks)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    index_path = os.path.join(
        VECTOR_FOLDER,
        f"{pdf_hash}.index"
    )

    metadata_path = os.path.join(
        VECTOR_FOLDER,
        f"{pdf_hash}.pkl"
    )

    faiss.write_index(index, index_path)

    with open(metadata_path, "wb") as f:

        pickle.dump(chunks, f)

    return index


# ----------------------------------------------------
# Load FAISS Index
# ----------------------------------------------------

def load_faiss_index(pdf_hash):
    """
    Load index and chunk metadata.
    """

    index_path = os.path.join(
        VECTOR_FOLDER,
        f"{pdf_hash}.index"
    )

    metadata_path = os.path.join(
        VECTOR_FOLDER,
        f"{pdf_hash}.pkl"
    )

    if not os.path.exists(index_path):

        return None, None

    index = faiss.read_index(index_path)

    with open(metadata_path, "rb") as f:

        chunks = pickle.load(f)

    return index, chunks


# ----------------------------------------------------
# Search Similar Chunks
# ----------------------------------------------------

def search_chunks(
    question,
    index,
    chunks,
    top_k=3
):
    """
    Search the most relevant chunks.
    """

    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    )

    distances, indices = index.search(
        question_embedding,
        top_k
    )

    results = []

    for idx in indices[0]:

        if idx < len(chunks):

            results.append(chunks[idx])

    return results


# ----------------------------------------------------
# Create or Load Index
# ----------------------------------------------------

def get_or_create_index(
    pdf_hash,
    chunks
):
    """
    Load existing index.
    If it doesn't exist, create it.
    """

    index, stored_chunks = load_faiss_index(pdf_hash)

    if index is not None:

        return index, stored_chunks

    index = build_faiss_index(
        chunks,
        pdf_hash
    )

    return index, chunks


# ----------------------------------------------------
# Debug
# ----------------------------------------------------

if __name__ == "__main__":

    sample_chunks = [

        "Operating System manages hardware resources.",

        "CPU Scheduling improves processor utilization.",

        "Deadlock occurs when processes wait forever.",

        "Virtual Memory allows larger programs."

    ]

    pdf_hash = "demo"

    index, chunks = get_or_create_index(
        pdf_hash,
        sample_chunks
    )

    results = search_chunks(

        "What is deadlock?",

        index,

        chunks

    )

    print()

    print("Search Results")

    print("=" * 60)

    for r in results:

        print(r)

        print("-" * 60)
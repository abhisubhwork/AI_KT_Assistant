import hashlib
import os


UPLOAD_FOLDER = "uploads"


def ensure_directories():
    """
    Create required project directories if they don't exist.
    """

    folders = [
        "uploads",
        "cache",
        "vectors"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)


def save_uploaded_file(uploaded_file):
    """
    Save uploaded PDF to uploads folder.
    """

    pdf_path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return pdf_path


def calculate_file_hash(uploaded_file):
    """
    Calculate SHA256 hash of uploaded PDF.
    """

    file_bytes = uploaded_file.getvalue()

    return hashlib.sha256(file_bytes).hexdigest()
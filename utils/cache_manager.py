import json
import os


CACHE_FOLDER = "cache"


def save_summary(file_hash, summary):

    path = os.path.join(
        CACHE_FOLDER,
        f"{file_hash}.json"
    )

    with open(path, "w", encoding="utf-8") as f:

        json.dump(
            {
                "summary": summary
            },
            f,
            ensure_ascii=False,
            indent=4
        )


def load_summary(file_hash):

    path = os.path.join(
        CACHE_FOLDER,
        f"{file_hash}.json"
    )

    if not os.path.exists(path):
        return None

    with open(path, "r", encoding="utf-8") as f:

        data = json.load(f)

    return data["summary"]
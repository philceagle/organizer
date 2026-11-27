from pathlib import Path
from config import CATEGORIES, UNKNOWN_CATEGORY


def classify_file(file_path):
    extension = Path(file_path).suffix.lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return UNKNOWN_CATEGORY
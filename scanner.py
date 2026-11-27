import os
from pathlib import Path
from config import CATEGORIES, UNKNOWN_CATEGORY


def scan_directory(directory):
    discovered_files = []

    excluded_folders = set(CATEGORIES.keys())
    excluded_folders.add(UNKNOWN_CATEGORY)

    for current_directory, subdirectories, filenames in os.walk(directory):

        # Prevent scanning category folders created by the organizer
        subdirectories[:] = [
            folder for folder in subdirectories
            if folder not in excluded_folders
        ]

        for filename in filenames:
            file_path = Path(current_directory) / filename

            if file_path.is_symlink():
                continue

            if file_path.is_file():
                discovered_files.append(file_path)

    return discovered_files
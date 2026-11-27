# Python File Organizer

A Python application that automatically organizes files into categorized folders based on their file extensions.

## Features

- Recursively scans directories and their subdirectories.
- Classifies files based on their extensions.
- Automatically creates category folders.
- Moves files while preserving the original directory structure.
- Handles duplicate filenames without overwriting existing files.
- Provides an organization preview before moving files.
- Reports successful and failed file movements.

## File Categories

- Documents
- Images
- Videos
- Audio
- Archives
- Code
- Executables
- Others (unknown file types)

## Technologies Used

- Python
- pathlib
- os
- shutil
- pytest

## Installation

1. Clone or download this repository.
2. Install pytest:

   `python -m pip install pytest`

## Usage

Run the application:

`python main.py`

Enter the directory you want to organize and review the proposed changes before confirming.

## Testing

Run automated tests using:

`python -m pytest -v`

## Purpose

This project demonstrates Python filesystem automation, directory traversal, file classification, modular programming, exception handling and automated testing.

**Note:** Test the application on sample directories before organizing important files.

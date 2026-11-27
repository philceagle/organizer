import shutil
from pathlib import Path

from scanner import scan_directory
from classifier import classify_file


def get_unique_destination(destination):
    """
    Generate a unique filename if the destination already exists.
    """

    if not destination.exists():
        return destination

    parent = destination.parent
    stem = destination.stem
    suffix = destination.suffix

    counter = 1

    while True:
        new_name = f"{stem}_{counter}{suffix}"
        new_destination = parent / new_name

        if not new_destination.exists():
            return new_destination

        counter += 1


def plan_organization(root_directory):
    """
    Scan files and determine their destination paths.
    Does not move any files.
    """

    root_directory = Path(root_directory).resolve()

    files = scan_directory(root_directory)

    planned_moves = []
    reserved_destinations = set()

    for file_path in files:

        category = classify_file(file_path)

        # Preserve the original subdirectory structure
        relative_parent = file_path.parent.relative_to(root_directory)

        category_directory = root_directory / relative_parent / category

        destination = category_directory / file_path.name

        # Avoid collisions with existing files and other planned moves
        counter = 1
        original_destination = destination

        while (
            destination.exists()
            or destination in reserved_destinations
        ):
            destination = (
                original_destination.parent /
                f"{original_destination.stem}_{counter}"
                f"{original_destination.suffix}"
            )

            counter += 1

        reserved_destinations.add(destination)

        planned_moves.append({
            "source": file_path,
            "destination": destination,
            "category": category
        })

    return planned_moves


def execute_organization(planned_moves):
    """
    Create destination folders and move files.
    """

    results = {
        "moved": 0,
        "failed": 0,
        "errors": []
    }

    for move in planned_moves:

        source = move["source"]
        destination = move["destination"]

        try:
            destination.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            # Recheck to avoid overwriting a file created since planning
            if destination.exists():
                destination = get_unique_destination(destination)

            shutil.move(str(source), str(destination))

            results["moved"] += 1

        except (OSError, shutil.Error) as error:

            results["failed"] += 1

            results["errors"].append({
                "file": str(source),
                "error": str(error)
            })

    return results
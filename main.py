from pathlib import Path

from organizer import (
    plan_organization,
    execute_organization
)

from reporter import (
    display_preview,
    display_results
)


def main():

    print("=" * 45)
    print("          PYTHON FILE ORGANIZER")
    print("=" * 45)

    directory = input("\nEnter the directory to organize: ").strip()

    if not directory:
        print("No directory provided.")
        return

    root_directory = Path(directory).expanduser()

    if not root_directory.exists():
        print("Error: Directory does not exist.")
        return

    if not root_directory.is_dir():
        print("Error: The provided path is not a directory.")
        return

    planned_moves = plan_organization(root_directory)

    display_preview(planned_moves)

    if not planned_moves:
        return

    print("\nDo you want to proceed with these changes?")

    confirmation = input("Enter YES to continue: ").strip()

    if confirmation != "YES":
        print("Organization cancelled.")
        return

    results = execute_organization(planned_moves)

    display_results(results)


if __name__ == "__main__":
    main()
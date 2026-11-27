from pathlib import Path

from classifier import classify_file
from scanner import scan_directory
from organizer import (
    plan_organization,
    execute_organization
)


def test_classify_file():

    assert classify_file("report.pdf") == "Documents"
    assert classify_file("photo.png") == "Images"
    assert classify_file("script.py") == "Code"
    assert classify_file("unknown.xyz") == "Others"


def test_recursive_scanning(tmp_path):

    school = tmp_path / "School"
    school.mkdir()

    project = school / "Projects"
    project.mkdir()

    (tmp_path / "report.pdf").write_text("Report")
    (school / "assignment.docx").write_text("Assignment")
    (project / "script.py").write_text("print('hello')")

    files = scan_directory(tmp_path)

    assert len(files) == 3


def test_preserve_directory_structure(tmp_path):

    school = tmp_path / "School"
    school.mkdir()

    file = school / "assignment.pdf"
    file.write_text("Assignment")

    planned = plan_organization(tmp_path)

    destination = planned[0]["destination"]

    assert destination.parent == school / "Documents"


def test_file_movement(tmp_path):

    file = tmp_path / "report.pdf"
    file.write_text("Report content")

    planned = plan_organization(tmp_path)

    results = execute_organization(planned)

    assert results["moved"] == 1
    assert results["failed"] == 0

    assert (tmp_path / "Documents" / "report.pdf").exists()
    assert not file.exists()


def test_filename_collision(tmp_path):

    documents = tmp_path / "Documents"
    documents.mkdir()

    (tmp_path / "report.pdf").write_text("New report")
    (documents / "report.pdf").write_text("Existing report")

    planned = plan_organization(tmp_path)

    destination = planned[0]["destination"]

    assert destination.name == "report_1.pdf"
from __future__ import annotations

from pathlib import Path

from .errors import InvalidInputDirectory, InvalidOutputPath


def validate_input_dir(input_dir: Path) -> None:
    if not input_dir.exists() or not input_dir.is_dir():
        raise InvalidInputDirectory(f"Input directory is not a folder: {input_dir}")


def validate_output_file(output_file: Path) -> None:
    # Allow non-existing file, but require parent directory to exist.
    parent = output_file.parent
    if not parent.exists() or not parent.is_dir():
        raise InvalidOutputPath(f"Output parent directory does not exist: {parent}")
    if output_file.name.strip() == "":
        raise InvalidOutputPath("Output filename is empty.")
    if output_file.suffix.lower() != ".pdf":
        raise InvalidOutputPath("Output file must end with .pdf")

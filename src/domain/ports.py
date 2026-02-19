from __future__ import annotations

from pathlib import Path
from typing import Protocol, Sequence

from .models import MergeOrder


class PdfRepository(Protocol):
    def list_pdfs(self, input_dir: Path) -> list[Path]:
        """Return a list of PDF file paths found in input_dir."""
        ...


class FileSorter(Protocol):
    def sort(self, files: Sequence[Path], order: MergeOrder) -> list[Path]:
        """Return files sorted according to the selected merge order."""
        ...
        
class PdfMergerService(Protocol):
    def merge(self, files: Sequence[Path], output_file: Path) -> None:
        """Merge given PDF files into output_file."""

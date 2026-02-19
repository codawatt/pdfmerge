from __future__ import annotations

from pathlib import Path
from typing import Sequence

from domain.ports import PdfMergerService


class PypdfMergerService(PdfMergerService):
    def merge(self, files: Sequence[Path], output_file: Path) -> None:
        from pypdf import PdfWriter

        output_file.parent.mkdir(parents=True, exist_ok=True)

        writer = PdfWriter()
        for pdf_path in files:
            writer.append(str(pdf_path))

        with output_file.open("wb") as f:
            writer.write(f)

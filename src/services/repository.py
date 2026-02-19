from __future__ import annotations

from pathlib import Path

from domain.ports import PdfRepository


class LocalPdfRepository(PdfRepository):
    def list_pdfs(self, input_dir: Path) -> list[Path]:
        return [p for p in input_dir.iterdir() if p.is_file() and p.suffix.lower() == ".pdf"]

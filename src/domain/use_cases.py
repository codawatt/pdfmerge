from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from .errors import NoPdfFilesFound
from .models import MergeRequest
from .ports import FileSorter, PdfMergerService, PdfRepository
from .validation import validate_input_dir, validate_output_file


@dataclass(frozen=True, slots=True)
class MergeResult:
    output_file: Path
    merged_count: int


class MergePdfsUseCase:
    """
    Application/domain use-case.
    Orchestrates listing -> sorting -> merging.
    """

    def __init__(
        self,
        repo: PdfRepository,
        sorter: FileSorter,
        merger: PdfMergerService,
    ) -> None:
        self._repo = repo
        self._sorter = sorter
        self._merger = merger

    def execute(self, req: MergeRequest) -> MergeResult:
        validate_input_dir(req.input_dir)
        validate_output_file(req.output_file)

        files = self._repo.list_pdfs(req.input_dir)
        if not files:
            raise NoPdfFilesFound(f"No PDFs found in: {req.input_dir}")

        ordered = self._sorter.sort(files, req.order)
        self._merger.merge(ordered, req.output_file)

        return MergeResult(output_file=req.output_file, merged_count=len(ordered))

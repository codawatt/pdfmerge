from __future__ import annotations

from pathlib import Path
from typing import Sequence

from domain.models import MergeOrder
from domain.ports import FileSorter


class DefaultFileSorter(FileSorter):
    def sort(self, files: Sequence[Path], order: MergeOrder) -> list[Path]:
        files_list = list(files)

        if order == MergeOrder.NAME_ASC:
            return sorted(files_list, key=lambda p: p.name.casefold())

        if order == MergeOrder.NAME_DESC:
            return sorted(files_list, key=lambda p: p.name.casefold(), reverse=True)

        if order == MergeOrder.DATE_ASC:
            return sorted(files_list, key=lambda p: p.stat().st_mtime)

        if order == MergeOrder.DATE_DESC:
            return sorted(files_list, key=lambda p: p.stat().st_mtime, reverse=True)

        return sorted(files_list, key=lambda p: p.name.casefold())

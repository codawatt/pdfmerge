from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class MergeOrder(str, Enum):
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"
    DATE_ASC = "date_asc"
    DATE_DESC = "date_desc"


@dataclass(frozen=True, slots=True)
class MergeRequest:
    input_dir: Path
    output_file: Path
    order: MergeOrder

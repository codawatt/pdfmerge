from __future__ import annotations

from pathlib import Path

from domain.errors import DomainError
from domain.models import MergeOrder, MergeRequest
from domain.use_cases import MergePdfsUseCase


class UiController:
    def __init__(self, use_case: MergePdfsUseCase) -> None:
        self._use_case = use_case

    def merge(self, input_dir: str, output_file: str, order_value: str) -> tuple[bool, str]:
        try:
            req = MergeRequest(
                input_dir=Path(input_dir),
                output_file=Path(output_file),
                order=MergeOrder(order_value),
            )
            result = self._use_case.execute(req)
            return True, f"Merged {result.merged_count} file(s) into:\n{result.output_file}"
        except ValueError:
            return False, "Invalid merge order selection."
        except DomainError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Unexpected error: {e}"

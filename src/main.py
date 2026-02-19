from __future__ import annotations

from domain.use_cases import MergePdfsUseCase
from services.merger import PypdfMergerService
from services.repository import LocalPdfRepository
from services.sorter import DefaultFileSorter
from ui.controller import UiController
from ui.tk_view import TkAppView


def main() -> None:
    repo = LocalPdfRepository()
    sorter = DefaultFileSorter()
    merger = PypdfMergerService()

    use_case = MergePdfsUseCase(repo=repo, sorter=sorter, merger=merger)
    controller = UiController(use_case=use_case)

    app = TkAppView(controller=controller)
    app.run()


if __name__ == "__main__":
    main()

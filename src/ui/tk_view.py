from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from domain.models import MergeOrder
from .controller import UiController


class TkAppView:
    def __init__(self, controller: UiController) -> None:
        self._controller = controller

        self._root = tk.Tk()
        self._root.title("PDF Folder Merger")
        self._root.resizable(False, False)

        pad = {"padx": 10, "pady": 6}

        # Input folder
        tk.Label(self._root, text="Input folder").grid(row=0, column=0, sticky="w", padx=10, pady=6)
        self._input_var = tk.StringVar()
        tk.Entry(self._root, textvariable=self._input_var, width=55).grid(row=0, column=1, padx=10, pady=6)
        tk.Button(self._root, text="Browse...", command=self._browse_input).grid(row=0, column=2, padx=10, pady=6)

        # Output file
        tk.Label(self._root, text="Output PDF").grid(row=1, column=0, sticky="w", padx=10, pady=6)
        self._output_var = tk.StringVar()
        tk.Entry(self._root, textvariable=self._output_var, width=55).grid(row=1, column=1, padx=10, pady=6)
        tk.Button(self._root, text="Browse...", command=self._browse_output).grid(row=1, column=2, padx=10, pady=6)

        # Merge order
        tk.Label(self._root, text="Merge order").grid(row=2, column=0, sticky="w", padx=10, pady=6)
        self._order_var = tk.StringVar(value=MergeOrder.DATE_ASC.value)
        self._order_combo = ttk.Combobox(
            self._root,
            textvariable=self._order_var,
            state="readonly",
            width=52,
            values=[
                MergeOrder.NAME_ASC.value,
                MergeOrder.NAME_DESC.value,
                MergeOrder.DATE_ASC.value,
                MergeOrder.DATE_DESC.value,
            ],
        )
        self._order_combo.grid(row=2, column=1, padx=10, pady=6, sticky="w")

        # Merge button
        tk.Button(self._root, text="Merge", command=self._on_merge, width=20).grid(
            row=3, column=1, padx=10, pady=6, sticky="e"
        )

    def run(self) -> None:
        self._root.mainloop()

    def _browse_input(self) -> None:
        folder = filedialog.askdirectory(title="Select input folder")
        if folder:
            self._input_var.set(folder)

    def _browse_output(self) -> None:
        file_path = filedialog.asksaveasfilename(
            title="Select output PDF",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
        )
        if file_path:
            self._output_var.set(file_path)

    def _on_merge(self) -> None:
        ok, msg = self._controller.merge(
            input_dir=self._input_var.get().strip(),
            output_file=self._output_var.get().strip(),
            order_value=self._order_var.get().strip(),
        )
        if ok:
            messagebox.showinfo("Done", msg)
        else:
            messagebox.showerror("Error", msg)

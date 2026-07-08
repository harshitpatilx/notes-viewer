import tkinter as tk
from tkinter import ttk


class PDFViewer(ttk.Frame):

    def __init__(self, parent):

        super().__init__(parent)

        self.create_widgets()

    def create_widgets(self):

        self.title = ttk.Label(
            self,
            text="No note selected",
            font=("Segoe UI", 18, "bold")
        )

        self.title.pack(anchor="w", padx=20, pady=(20, 5))

        self.subject = ttk.Label(
            self,
            text="",
            font=("Segoe UI", 11)
        )

        self.subject.pack(anchor="w", padx=20)

        self.placeholder = ttk.Label(
            self,
            text="\n\nPDF Viewer Area",
            font=("Segoe UI", 16)
        )

        self.placeholder.pack(expand=True)
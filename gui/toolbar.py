import tkinter as tk
from tkinter import ttk


class Toolbar(ttk.Frame):

    def __init__(self, parent):

        super().__init__(parent, padding=8)

        self.create_widgets()

    def create_widgets(self):

        self.page_label = ttk.Label(
            self,
            text="Page 0 / 0"
        )

        self.page_label.pack(side="left", padx=10)

        ttk.Label(
            self,
            text="Jump:"
        ).pack(side="left", padx=(30, 5))

        self.page_entry = ttk.Entry(
            self,
            width=6
        )

        self.page_entry.pack(side="left")

        ttk.Button(
            self,
            text="Go"
        ).pack(side="left", padx=5)

        self.zoom_label = ttk.Label(
            self,
            text="100%"
        )

        self.zoom_label.pack(side="right", padx=10)
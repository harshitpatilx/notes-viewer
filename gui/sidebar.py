import tkinter as tk
from tkinter import ttk


class Sidebar(ttk.Frame):

    def __init__(self, parent):

        super().__init__(parent, width=300)

        self.pack_propagate(False)

        self.create_widgets()

    def create_widgets(self):

        title = ttk.Label(
            self,
            text="Notes",
            font=("Segoe UI", 16, "bold")
        )

        title.pack(anchor="w", padx=10, pady=(10, 5))

        self.tree = ttk.Treeview(self)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )
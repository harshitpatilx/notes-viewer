from tkinter import ttk


class PDFViewer(ttk.Frame):

    def __init__(self, parent, state):

        super().__init__(parent)

        self.state = state

        self.create_widgets()

    def create_widgets(self):

        self.title_label = ttk.Label(
            self,
            text="No note selected",
            font=("Segoe UI", 20, "bold")
        )

        self.title_label.pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )
        
        self.subject_label = ttk.Label(
            self,
            text="",
            font=("Segoe UI", 11)
        )

        self.subject_label.pack(
            anchor="w",
            padx=20
        )

        ttk.Separator(self).pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.placeholder = ttk.Label(
            self,
            text="PDF Viewer Coming Soon",
            font=("Segoe UI", 16)
        )

        self.placeholder.pack(expand=True)

    def open_note(self, note):

        self.state.current_note = note

        self.title_label.config(
            text=note.topic
        )

        self.subject_label.config(
            text=note.display_subject
        )
from tkinter import ttk


class Sidebar(ttk.Frame):

    def __init__(self, parent):

        super().__init__(parent, width=300)

        self.pack_propagate(False)

        self.note_map = {}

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

    def populate(self, notes):

        self.tree.delete(*self.tree.get_children())
        self.note_map.clear()

        subjects = {}

        icons = {
            "Maths": "📘",
            "Physics": "⚛",
            "Chemistry": "🧪"
        }

        for subject in icons:

            item = self.tree.insert(
                "",
                "end",
                text=f"{icons[subject]} {subject}",
                open=True
            )

            subjects[subject] = item

        for note in notes:

            node = self.tree.insert(
                subjects[note["subject"]],
                "end",
                text=f'{note["code"]}  {note["topic"]}'
            )

            self.note_map[node] = note

    def bind_selection(self, callback):

        def selected(event):

            item = self.tree.focus()

            if item in self.note_map:
                callback(self.note_map[item])

        self.tree.bind("<<TreeviewSelect>>", selected)
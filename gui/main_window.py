import tkinter as tk
from tkinter import ttk

from gui.sidebar import Sidebar
from gui.pdf_viewer import PDFViewer
from gui.toolbar import Toolbar
from gui.menu import MenuBar
from core.library import Library
from core.app_state import AppState


class MainWindow:

    def __init__(self, root):

        self.root = root

        self.root.title("Notes Viewer")
        self.root.geometry("1400x850")
        self.root.minsize(1000, 700)

        self.create_layout()

        self.library = Library()

        notes = self.library.load_notes()

        self.sidebar.populate(notes)

        self.sidebar.bind_selection(self.open_note)

        self.state = AppState()

    def create_layout(self):

        # -----------------------------
        # Menu
        # -----------------------------
        MenuBar(self.root)

        # -----------------------------
        # Main container
        # -----------------------------
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True)

        # Sidebar width stays fixed
        self.main_frame.columnconfigure(0, weight=0)

        # Viewer expands
        self.main_frame.columnconfigure(1, weight=1)

        self.main_frame.rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = Sidebar(self.main_frame)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        # PDF Viewer
        self.viewer = PDFViewer(
            self.main_frame,
            self.state
        )
        self.viewer.grid(row=0, column=1, sticky="nsew")

        # Toolbar
        self.toolbar = Toolbar(self.root)
        self.toolbar.pack(fill="x")
    
    def open_note(self, note):

        self.viewer.open_note(note)

        print(note.path)
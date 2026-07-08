import tkinter as tk


class MenuBar:

    def __init__(self, root):

        menubar = tk.Menu(root)

        file_menu = tk.Menu(
            menubar,
            tearoff=0
        )

        file_menu.add_command(label="Open Notes Folder")
        file_menu.add_command(label="Refresh Library")
        file_menu.add_separator()
        file_menu.add_command(
            label="Exit",
            command=root.quit
        )

        menubar.add_cascade(
            label="File",
            menu=file_menu
        )

        root.config(menu=menubar)
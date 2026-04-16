from tools.organizer import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog


class TabOrganizer(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔍 FILE ORGANIZER ENGINE")

        self.src_var = tk.StringVar()
        self.make_browse_row("Source:", self.src_var, self.browse_src)

        self.make_button("Organize Now", command=self.command)

        self.tree = None


    def browse_src(self):
        path = filedialog.askdirectory()
        self.src_var.set(path)


    def command(self):

        path = self.src_var.get()

        if not path:
            return

        data = file_organizer(path)

        header = list(data[0].keys())

        if self.tree is None:

            widths = [120] * len(header)
            self.tree = self.make_treeview(header, widths)

        else:

            self.tree["columns"] = header

            for col in header:
                self.tree.heading(col, text=col)

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)
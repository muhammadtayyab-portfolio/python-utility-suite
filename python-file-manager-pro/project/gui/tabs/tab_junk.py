from tools.junk_cleaner import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog


class TabJunk(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔍 JUNK CLEANER ENGINE")

        self.src_var = tk.StringVar()

        self.make_browse_row("Source:", self.src_var, self.browse_src)

        self.make_button("Scan Junk", command=self.command)

        # delete button ek hi baar create
        self.make_button("Delete Junk", command=self.del_command)

        self.tree = None
        self.files = []


    def browse_src(self):
        path = filedialog.askdirectory()
        self.src_var.set(path)


    def command(self):

        self.files = scan_junk(self.src_var.get())

        data = show_report(self.files)

        header = list(data[0].keys())

        # create tree only first time
        if self.tree is None:
            self.tree = self.make_treeview(header,[80,200,120,400])

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)


    def del_command(self):

        if not self.files:
            return

        data = delete_junk(self.files)

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)
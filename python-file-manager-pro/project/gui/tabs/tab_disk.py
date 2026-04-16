from tools.disk_analyzer import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog


class TabDisk(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔍 DISK ANALYZER ENGINE")

        self.src_var = tk.StringVar()

        self.make_browse_row("Source:", self.src_var, self.browse_src)

        self.make_button("Analyze Disk", command=self.command)

        self.tree = None


    def browse_src(self):
        path = filedialog.askdirectory()
        self.src_var.set(path)


    def command(self):

        data = analyze_disk(self.src_var.get())

        header = list(data[0].keys())

        # create tree only first time
        if self.tree is None:
            self.tree = self.make_treeview(header,[80,200,120,120,400])

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)
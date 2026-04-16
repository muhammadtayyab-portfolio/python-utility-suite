from tools.backup import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog, ttk


class TabBackup(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔍 FOLDER BACKUP ENGINE")

        self.src_var = tk.StringVar()
        self.make_browse_row("Source:", self.src_var, self.browse_src)

        self.dst_var = tk.StringVar()
        self.make_entry_row("Destination Path:", self.dst_var, self.browse_dst)

        self.make_button("Backup Now", command=self.command)

       
        self.tree = None


    def browse_src(self):
        path = filedialog.askdirectory()
        self.src_var.set(path)


    def browse_dst(self):
        path = filedialog.askdirectory()
        self.dst_var.set(path)


    def command(self):

        data = create_backup(
            self.src_var.get(),
            self.dst_var.get()
        )

        header = list(data[0].keys())

       
        if self.tree is None:
            self.tree = self.make_treeview(header, [80,200,300])

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)
from tools.renamer import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog, ttk


class TabRenamer(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔍 FILES RENAMER ENGINE")

        self.src_var = tk.StringVar()
        self.name = tk.StringVar()
        self.ext = tk.StringVar()

        self.make_browse_row("Source:", self.src_var, self.browse_src)

        # File Name
        frame = ttk.Frame(self)
        frame.pack(fill="x", pady=3)

        ttk.Label(
            frame,
            text="File name:",
            font=("Consolas",16,"bold"),
            width=12
        ).pack(side="left", padx=(10,4))

        ttk.Entry(
            frame,
            textvariable=self.name
        ).pack(side="left", fill="x", expand=True, padx=4, ipady=4)

        # Extension
        frame = ttk.Frame(self)
        frame.pack(fill="x", pady=3)

        ttk.Label(
            frame,
            text="File Ext:",
            font=("Consolas",16,"bold"),
            width=12
        ).pack(side="left", padx=(10,4))

        ttk.Entry(
            frame,
            textvariable=self.ext
        ).pack(side="left", fill="x", expand=True, padx=4, ipady=4)

        self.make_button("Rename Now", command=self.command)
        self.make_button("Undo Rename", command=self.redo)

        self.tree = None




    def browse_src(self):

        path = filedialog.askdirectory()

        self.src_var.set(path)




    def command(self):

        data = rename_files(
            self.src_var.get(),
            self.name.get(),
            self.ext.get()
        )

        self.show_table(data)




    def redo(self):

        data = undo_rename()

        self.show_table(data)




    def show_table(self, data):

        header = list(data[0].keys())

        if self.tree is None:

            self.tree = self.make_treeview(header, [120]*len(header))

        else:

            self.tree["columns"] = header

            for col in header:
                self.tree.heading(col, text=col)

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)
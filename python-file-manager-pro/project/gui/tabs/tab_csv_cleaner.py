from tools.csv_cleaner import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog, ttk


class TabCsvCleaner(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔍 CSV CLEANER ENGINE")

        self.src_var = tk.StringVar()
        self.make_browse_row("Source:", self.src_var, self.browse_src)

        self.dst_var = tk.StringVar()
        self.name = tk.StringVar()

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

        self.make_entry_row("Destination Path:", self.dst_var, command=self.browse_dst)

        self.make_button("Clean Now", command=self.command)

        
        self.tree = None


    def browse_src(self):
        path = filedialog.askopenfilename(filetypes=[("CSV Files","*.csv")])
        self.src_var.set(path)


    def browse_dst(self):
        path = filedialog.askdirectory()
        self.dst_var.set(path)


    def command(self):

        data = clean_csv(
            self.src_var.get(),
            self.name.get(),
            self.dst_var.get()
        )

        header = list(data[0].keys())

        
        if self.tree is None:
            self.tree = self.make_treeview(header,[80,250,120])

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)
from tools.search import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog, ttk


class TabSearch(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔍 FILE SEARCH ENGINE")

        self.src_var = tk.StringVar()
        self.user_var = tk.StringVar()
        self.search_type = tk.StringVar()
        self.max_size = tk.StringVar()
        self.min_size = tk.StringVar()

        self.make_browse_row("Source:", self.src_var, self.browse_src)

        self.radio_btn(
            self.search_type,
            ["name","ext","keyword","size"],
            command=self.mode_commad
        )

        self.input_frame = None
        self.tree = None

        # Search button only once
        self.make_button("Search", command=self.command)


    def browse_src(self):
        path = filedialog.askdirectory()
        self.src_var.set(path)


    def mode_commad(self):

        mode = self.search_type.get()

        if self.input_frame:
            self.input_frame.destroy()

        self.input_frame = ttk.Frame(self)
        self.input_frame.pack(fill="x", pady=3)

        if mode in ["name","ext","keyword"]:

            ttk.Label(
                self.input_frame,
                text="Please Enter",
                width=12
            ).pack(side="left", padx=(10,4))

            ttk.Entry(
                self.input_frame,
                textvariable=self.user_var
            ).pack(side="left", fill="x", expand=True, padx=4)

        elif mode == "size":

            ttk.Label(
                self.input_frame,
                text="Min Size:",
                width=12
            ).pack(side="left", padx=(10,4))

            ttk.Entry(
                self.input_frame,
                textvariable=self.min_size
            ).pack(side="left", fill="x", expand=True, padx=4)

            ttk.Label(
                self.input_frame,
                text="Max Size:",
                width=12
            ).pack(side="left", padx=(10,4))

            ttk.Entry(
                self.input_frame,
                textvariable=self.max_size
            ).pack(side="left", fill="x", expand=True, padx=4)


    def command(self):

        mode = self.search_type.get().lower()

        if mode == "name":
            data = search_by_name(self.src_var.get(), self.user_var.get())

        elif mode == "ext":
            data = search_by_extension(self.src_var.get(), self.user_var.get())

        elif mode == "keyword":
            data = search_by_keyword(self.src_var.get(), self.user_var.get())

        elif mode == "size":
            data = search_by_size(
                self.src_var.get(),
                self.min_size.get(),
                self.max_size.get()
            )

        else:
            return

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
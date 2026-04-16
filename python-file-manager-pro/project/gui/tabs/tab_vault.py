from tools.vault import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog, ttk


class TabVault(BaseTab):

    def __init__(self, parent):
        super().__init__(parent)

        self.make_title("🔒 FILE VAULT")

        self.pass_var = tk.StringVar()
        self.new_pass = tk.StringVar()
        self.file_var = tk.StringVar()

        
        self.make_entry_row("Password:", self.pass_var, self.dummy)

        
        self.make_browse_row("File:", self.file_var, self.browse_file)

        
        self.make_button("Setup Vault", self.setup_command)
        self.make_button("Lock File", self.lock_command)
        self.make_button("Unlock File", self.unlock_command)
        self.make_button("List Vault", self.list_command)

        
        frame = ttk.Frame(self)
        frame.pack(fill="x", pady=3)

        ttk.Label(
            frame,
            text="New Pass:",
            font=("Consolas",16,"bold"),
            width=12
        ).pack(side="left", padx=(10,4))

        ttk.Entry(
            frame,
            textvariable=self.new_pass
        ).pack(side="left", fill="x", expand=True, padx=4, ipady=4)

        self.make_button("Change Password", self.change_command)

        self.tree = None


    def dummy(self):
        pass


    def browse_file(self):
        path = filedialog.askopenfilename()
        self.file_var.set(path)



    def setup_command(self):

        data = setup_vault(self.pass_var.get())

        self.show_table(data)


    def lock_command(self):

        data = lock_file(
            self.file_var.get(),
            self.pass_var.get()
        )

        self.show_table(data)


    def unlock_command(self):

        file_name = self.file_var.get().split("/")[-1]

        data = unlock_file(
            file_name,
            self.pass_var.get()
        )

        self.show_table(data)


    def list_command(self):

        data = list_vault(self.pass_var.get())

        self.show_table(data)


    def change_command(self):

        data = change_password(
            self.pass_var.get(),
            self.new_pass.get()
        )

        self.show_table(data)



    def show_table(self, data):

        header = list(data[0].keys())

        if self.tree is None:
            self.tree = self.make_treeview(header, [80,200,400])

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree, rows)
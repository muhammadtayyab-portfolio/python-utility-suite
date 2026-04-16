from tools.notes import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import ttk


class TabNotes(BaseTab):

    def __init__(self,parent):
        super().__init__(parent)

        self.make_title("📝 NOTES MANAGER")

        self.title_var = tk.StringVar()
        self.search_var = tk.StringVar()

        # Title
        self.make_entry_row("Title:",self.title_var,self.dummy)

        # Content
        frame = ttk.Frame(self)
        frame.pack(fill="x", pady=3)

        ttk.Label(
            frame,
            text="Content:",
            font=("Consolas",16,"bold"),
            width=12).pack(side="left", padx=(10,4))

        self.content_box = tk.Text(frame,height=4)
        self.content_box.pack(side="left",fill="x",expand=True,padx=4)

        # Buttons
        self.make_button("Add Note",self.add_command)
        self.make_button("List Notes",self.list_command)

        # Search
        self.make_entry_row("Search:",self.search_var,self.dummy)
        self.make_button("Search Note",self.search_command)

        self.make_button("View Note",self.view_command)
        self.make_button("Delete Note",self.delete_command)

        self.tree = None


    def dummy(self):
        pass


    def add_command(self):

        title = self.title_var.get()
        content = self.content_box.get("1.0","end").strip()

        data = add_note(title,content)

        self.show_table(data)


    def list_command(self):

        data = list_notes()

        self.show_table(data)


    def search_command(self):

        keyword = self.search_var.get()

        data = search_note(keyword)

        self.show_table(data)


    def view_command(self):

        title = self.title_var.get()

        data = view_note(title)

        self.show_table(data)


    def delete_command(self):

        title = self.title_var.get()

        data = delete_note(title)

        self.show_table(data)




    def show_table(self,data):

        header = list(data[0].keys())

        if self.tree is None:

            self.tree = self.make_treeview(header,[60,200,200,300])

        else:

            self.tree["columns"] = header

            for col in header:
                self.tree.heading(col,text=col)

        rows = [list(row.values()) for row in data]

        self.insert_rows(self.tree,rows)
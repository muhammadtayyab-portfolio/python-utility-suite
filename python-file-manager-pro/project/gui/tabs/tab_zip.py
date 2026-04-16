from project.tools.zip_backup import *
from gui.tabs import BaseTab
import tkinter as tk
from tkinter import filedialog,ttk

class TabZip(BaseTab):
    def __init__(self, parent):
        super().__init__(parent)
        self.make_title("🔍 FILE ZIP ENGINE")

        self.src_var = tk.StringVar()
        self.make_browse_row("Source:",self.src_var,self.browse_src)
        self.dst_var = tk.StringVar()
        self.make_entry_row("Destination Path:",self.dst_var,command=self.browse_dst)
        self.make_button("Zip Now",command=self.command)

    def browse_src(self):
        path = filedialog.askdirectory()
        self.src_var.set(path)
    
    def browse_dst(self):
        path = filedialog.askdirectory()
        self.dst_var.set(path)
    
    def command(self):
        bakup_path = create_zip_backup(self.src_var.get(),self.dst_var.get())
        data = show_zip_contents(bakup_path)
        header = list(data[0].keys())
        
        tree = self.make_treeview(header,[50,50,50,50])
        self.clear_tree(tree)
        
        rows = []
        for row in data:
            rows.append(list(row.values()))
        self.insert_rows(tree,rows)

        cleanup_old_backups(self.dst_var.get())
            
            

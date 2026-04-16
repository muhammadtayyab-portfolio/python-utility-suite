from tkinter import ttk

FONT_TITLE = ("Consolas", 16, "bold")
FONT_LABEL = ("Consolas", 16,"bold")
FONT_BTN   = ("Consolas", 10, "bold")


class BaseTab(ttk.Frame):
    def __init__(self,parent):
        super().__init__(parent)

    def make_title(self,text):
        ttk.Label(
            self,
            text=text,
            font=FONT_TITLE).pack(anchor="w", pady=(10, 5))
        
        ttk.Separator(
            self,
            orient="horizontal"
        ).pack(fill='x', padx=20, pady=(5,20))

    def make_browse_row(self, label, var, command):
        frame = ttk.Frame(self)
        frame.pack(fill="x", pady=3)
        ttk.Label(
            frame,
            text=label,
            font=FONT_LABEL,
            width=12).pack(side="left", padx=(10,4))
        
        ttk.Entry(
            frame,
            textvariable=var).pack(side="left",fill="x",expand=True, padx=4, ipady=4)
        
        ttk.Button(frame,text="Browse",command=command).pack(side="left",padx=(4, 10), ipady=3, ipadx=6)
    

    def make_entry_row(self, label, var,command):
        frame = ttk.Frame(self)
        frame.pack(fill="x", pady=3)
        ttk.Label(
            frame,
            text=label,
            font=FONT_LABEL,
            width=12).pack(side="left", padx=(10,4))
        
        ttk.Entry(
            frame,
            textvariable=var).pack(side="left",fill="x",expand=True, padx=4, ipady=4)
        ttk.Button(frame,text="Browse",command=command).pack(side="left",padx=(4, 10), ipady=3, ipadx=6)
        
        
    def make_button(self, text, command):
        ttk.Button(
            self,
            text=text, 
            command=command).pack(pady=8, ipady=6, ipadx=20)
    
    def radio_btn(self,var, buttons_names, command=None):

        frame = ttk.LabelFrame(self, text="Search Type")
        frame.pack(fill="x", padx=10, pady=10)

        for name in buttons_names:
            ttk.Radiobutton(
                frame,
                text=name,
                variable=var,
                value=name,
                command=command
            ).pack(anchor="w")

    def make_treeview(self, columns, widths):
        if not widths:
            widths = [150] * len(columns)
        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, pady=(10, 0))

        y_sc = ttk.Scrollbar(frame, orient="vertical")
        y_sc.pack(side="right", fill="y")

        x_sc = ttk.Scrollbar(frame, orient="horizontal")
        x_sc.pack(side="bottom", fill="x")

        tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings",
            yscrollcommand=y_sc.set,
            xscrollcommand=x_sc.set)
        tree.heading("#0", text="")
        tree.column("#0", width=0, stretch=False)
        for col, width in zip(columns, widths):
            tree.heading(col, text=col)
            tree.column(col, width=width, minwidth=50)
        
        tree.pack(fill="both", expand=True)
        y_sc.config(command=tree.yview)
        x_sc.config(command=tree.xview)

        return tree
    
    def clear_tree(self, tree):
        for row in tree.get_children():
            tree.delete(row)

    def insert_rows(self, tree, rows):
        self.clear_tree(tree)
        for i, row in enumerate(rows):
            tree.insert("", "end", values=row)
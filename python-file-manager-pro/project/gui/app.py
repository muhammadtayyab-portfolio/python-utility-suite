from tkinter import ttk


from gui.tabs.tab_search import TabSearch
from gui.tabs.tab_organizer import TabOrganizer
from gui.tabs.tab_backup import TabBackup
from gui.tabs.tab_zip import TabZip
from gui.tabs.tab_csv_cleaner import TabCsvCleaner
from gui.tabs.tab_csv_merger import TabCsvMerger
from gui.tabs.tab_renamer import TabRenamer
from gui.tabs.tab_junk import TabJunk
from gui.tabs.tab_disk import TabDisk
from gui.tabs.tab_notes import TabNotes
from gui.tabs.tab_vault import TabVault
BG      = "#0f0f1a"
PANEL   = "#1a1a2e"
ACCENT  = "#00d4ff"
ACCENT2 = "#7b2fff"
TEXT    = "#e0e0e0"
SUBTEXT = "#888899"
class App:
    def __init__(self,root):
        self.window = root
        self.window.geometry("1000x680")
        self.window.title("🐍 Python File Manager Pro")
        self.window.resizable(True, True)

        self._build_header()
        self._build_notebook()

    def _build_header(self):
        header = ttk.Frame(self.window)
        header.pack(fill="x",padx=20,pady=15)

        ttk.Label(
            header,
            text="🐍 PYTHON FILE MANAGER PRO",
            font=("Consolas",20,"bold")).pack(side="left")
        
        ttk.Label(
            header,
            text="v1.0  |  11 Tools",
            font=("Consolas",10,"bold")).pack(side="right")
        
        ttk.Separator(
            self.window, 
            orient="horizontal").pack(fill="x", padx=20, pady=8)
    
    def _build_notebook(self):
        self.notbook = ttk.Notebook(self.window)
        self.notbook.pack(fill="both",expand=True,padx=10, pady=20)

        tabs = [
            ("📁 Organizer",  TabOrganizer),
            ("🔍 Search",     TabSearch),
            ("🧹 Junk       ",       TabJunk),
            ("✏️ Renamer       ",    TabRenamer),
            ("📊 Disk",       TabDisk),
            ("🔗 CSV Merger", TabCsvMerger),
            ("💾 Backup",     TabBackup),
            ("📝 Notes",      TabNotes),
            ("🔒 Vault",      TabVault),
            ("🗜️ Zip       ",        TabZip),
            ("🧽 CSV Cleaner",TabCsvCleaner),
         ]
        
        for tab_name , tab_class in tabs:
            tab = tab_class(self.notbook)
            self.notbook.add(tab,text=tab_name)
        
# 🐍 Python File Manager Pro

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![GUI](https://img.shields.io/badge/GUI-Tkinter-orange)
![Storage](https://img.shields.io/badge/Storage-CSV-lightgrey)
![Status](https://img.shields.io/badge/Status-Stable-success)
![License](https://img.shields.io/badge/License-MIT-green)

> A powerful multi-tool desktop utility built with **Python (Tkinter)** that provides file management, automation, and system utilities in a single GUI application.

---

## 🚀 Features

This project includes **11 integrated tools**:

### 📁 File Management
- 📁 File Organizer (auto-categorize files)
- ✏️ File Renamer (batch rename with undo support)
- 🗜️ ZIP Backup Tool (create & manage backups)
- 💾 Folder Backup Engine (timestamped backups)

### 🔍 Search & Analysis
- 🔍 Advanced File Search (name, extension, keyword, size)
- 📊 Disk Analyzer (largest files + storage usage view)

### 🧹 Cleanup Tools
- 🧽 CSV Cleaner (remove duplicates & empty rows)
- 🔗 CSV Merger (merge multiple CSV files)
- 🧹 Junk File Cleaner (detect & delete junk safely)

### 📝 Productivity Tools
- 📝 Notes Manager (add, search, view, delete notes)
- 🔒 File Vault (password-protected file locking system)

---

---

## 🖥️ GUI Preview

📸 ![Main Screen](gui1.png)
📸 ![Main Screen](gui2.png)
📸 ![Main Screen](gui3.png)
📸 ![Main Screen](gui4.png)
📸 ![Main Screen](gui5.png)
📸 ![Main Screen](gui6.png)
📸 ![Main Screen](gui7.png)
📸 ![Main Screen](gui8.png)
📸 ![Main Screen](gui9.png)
📸 ![Main Screen](gui10.png)
📸 ![Main Screen](gui11.png)

---

## 🧠 Tech Stack

- Python 3.x
- Tkinter (GUI framework)
- ttk (modern widgets)
- pathlib
- shutil
- shelve (local database storage)
- zipfile
- send2trash

---

## 🏗️ Project Structure

```

project/
│── gui/
│   ├── app.py
│   └── tabs/
│       ├── tab_backup.py
│       ├── tab_search.py
│       ├── tab_organizer.py
│       ├── tab_disk.py
│       ├── tab_notes.py
│       ├── tab_vault.py
│       ├── tab_zip.py
│       ├── tab_csv_cleaner.py
│       ├── tab_csv_merger.py
│       ├── tab_junk.py
│       └── tab_renamer.py
│
│── tools/
│   ├── backup.py
│   ├── csv_cleaner.py
│   ├── csv_merger.py
│   ├── disk_analyzer.py
│   ├── junk_cleaner.py
│   ├── notes.py
│   ├── organizer.py
│   ├── renamer.py
│   ├── search.py
│   ├── vault.py
│   └── zip_backup.py
│
│── db/
│── main.py
│── README.md

````

---

## ⚙️ Installation

### 1. Clone Repository
```bash
git clone https://github.com/muhammadtayyab-portfolio/python-file-manager-pro.git
cd python-file-manager-pro
````

### 2. Install Dependencies

```bash
pip install send2trash
```

---

## ▶️ Run Application

```bash
python main.py
```

---

## 🔐 File Vault Security

* Password-based vault system
* Files are moved to hidden `.vault` directory
* Password is required to lock/unlock files

⚠️ Note: Password is stored locally using `shelve` (not encrypted in current version)

---

## 📊 Example Tools

### 🧹 Junk Cleaner

* Detects `.tmp`, `.log`, `.cache`, `.bak` files
* Moves deleted files to recycle bin (safe delete)

### 📁 File Organizer

* Automatically sorts files into categories:

  * Images
  * Videos
  * Documents
  * Audio
  * Archives
  * Code
  * Others

---

## 🧠 Future Improvements

* [ ] Encryption for Vault passwords
* [ ] Dark/Light theme UI
* [ ] Progress bars for heavy tasks
* [ ] Drag & drop support
* [ ] Better error handling layer
* [ ] Logging system

---

## 👨‍💻 Author

**Developed by:** Muhammad Tayyab
**GitHub:** [https://github.com/muhammadtayyab-portfolio](https://github.com/muhammadtayyab-portfolio)

---

## ⭐ Show Support

If you like this project:

* ⭐ Star the repo
* 🍴 Fork it
* 🛠️ Improve it


# 🔐 SecureVault Password Manager

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![GUI](https://img.shields.io/badge/GUI-Tkinter-orange)
![Storage](https://img.shields.io/badge/Storage-CSV-lightgrey)
![Status](https://img.shields.io/badge/Status-Stable-success)
![License](https://img.shields.io/badge/License-MIT-green)

> 🔒 A secure and user-friendly **Password Manager GUI** built with Tkinter for generating, validating, and storing credentials safely.

---

## ✨ Features

* 🔑 Strong password generator (8–32 chars)
* 🛡️ Advanced password validation rules
* 💾 Save credentials (Website, Email, Password)
* 🔍 Search stored records
* 📊 Display all saved data (TreeView)
* ⚠️ Input validation with alerts
* 📁 Persistent storage using CSV

---

## 🧠 Password Rules

* Minimum 8 and maximum 32 characters
* Must include at least **2 of the following**:

  * Letters
  * Numbers
  * Symbols
* ❌ No repeated characters (aaa)
* ❌ No sequences (abc, 123)
* ❌ Cannot contain username
* ❌ Blocks common weak passwords

---

## 🖥️ GUI Preview

📸 ![Main Screen](SecureVault-Password-Manager.png)

---

## 📂 Project Structure

```bash
project/
│
├── main.py
├── GUI.py
├── pass_gen.py
├── helper.py
├── records/
│   └── data.csv
├── logo.png
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/muhammadtayyab-portfolio/securevault-password-manager.git
cd securevault-password-manager
```

---

## ▶️ Run

```bash
python main.py
```

---

## 🛠️ Built With

* Python 🐍
* Tkinter 🎨
* CSV 📁
* ttk (Treeview UI)

---

## 🚀 How to Use

1. Enter **Website & Email**
2. Click **Generate Password**
3. Click **Add** to save
4. Use **Show All** to view data
5. Use **Search** to find entries

---

## ⚠️ Limitations

* Passwords stored in plain text (not encrypted)
* No authentication system

---

## 🚀 Future Improvements

* 🔐 Password encryption (AES / hashing)
* 🔑 Master login system
* 📦 Database integration (SQLite)
* 🌙 Dark mode UI
* 📋 Copy-to-clipboard feature

---

## 👨‍💻 Author

Your Name

---

## 📜 License

MIT License


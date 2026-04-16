# 🍅 FocusFlow Pomodoro Timer

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![GUI](https://img.shields.io/badge/GUI-Tkinter-orange)
![Status](https://img.shields.io/badge/Status-Stable-success)
![License](https://img.shields.io/badge/License-MIT-green)

> ⏳ A clean and minimal **Pomodoro Timer GUI** built with Tkinter to boost productivity and focus.

---

## ✨ Features

* ⏱️ 25-minute focused work sessions
* ☕ Short & long break automation
* 🔁 Smart session cycle logic
* 🎯 Visual timer countdown
* 🔄 Reset functionality
* 🎨 Clean and minimal UI

---

## 🧠 How It Works

The Pomodoro technique follows this cycle:

1. 🟢 Work (25 min)
2. 🟡 Short Break (5 min)
3. 🔁 Repeat
4. 🔴 Long Break after 4 sessions

---

## 🖥️ GUI Preview

📸 ![Main Screen](FocusFlow-Pomodoro-Timer.png)

---

## 📂 Project Structure

```bash
project/
│
├── main.py
├── tomato.png
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/muhammadtayyab-portfolio/focusflow-pomodoro-timer.git
cd focusflow-pomodoro-timer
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

---

## ⚠️ Note

* Timer speed is currently set to:

```python
screen.after(1, count_down, count - 1)
```

👉 For real-time usage, change to:

```python
screen.after(1000, count_down, count - 1)
```

---

## 🚀 Future Improvements

* 🔔 Sound notification
* 📊 Session tracking
* 🌙 Dark mode
* ⏸️ Pause/Resume feature
* 📱 Modern UI (CustomTkinter)

---

## 👨‍💻 Author

Muhammad Tayyab

---

## 📜 License

MIT License


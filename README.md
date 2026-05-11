# 🔄 restart-system

A cross-platform PC restart tool with a fullscreen hacker-style glitch animation — built in Python.

---

## ✨ What It Does

- Plays a **fullscreen hacker glitch animation** for up to 10 seconds
- Then **restarts your machine** automatically
- Loops every **2 minutes** until stopped
- Works on **Windows, Linux, and macOS**

---

## 📁 Project Structure

```
restart-system/
├── restart_loop.py     ← main script
├── install_pygame.log  ← pygame install log
└── README.md
```

---

## ⚙️ Requirements

- Python 3.x
- pygame

Install dependencies:

```bash
pip install pygame
```

---

## 🚀 Usage

```bash
python restart_loop.py
```

> ⚠️ **Warning:** This script will restart your computer. Run it only when you intend to reboot.

---

## 🖥️ Platform Support

| OS      | Restart Command         |
|---------|-------------------------|
| Windows | `shutdown /r /t 0`      |
| Linux   | `sudo reboot`           |
| macOS   | `sudo shutdown -r now`  |

---

## 🔁 Loop Behavior

The script runs in a continuous loop:

1. Plays the glitch animation
2. Restarts the PC
3. After reboot, waits 120 seconds, then repeats

To stop the loop before it restarts, press `Ctrl+C` in the terminal.

---

## 👨‍💻 Author

**Mohammadreza Nouriyani** — [mohixcodee](https://github.com/mhmdrzanouriyani)

- YouTube: [@Mohixcode](https://www.youtube.com/@Mohixcode)
- Instagram: [@mohixcodee](https://www.instagram.com/mohixcodee)

---

## 📄 License

MIT License — free to use and modify.

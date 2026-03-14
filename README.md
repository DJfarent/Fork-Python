# Floating Fork

Forks randomly appear when you press keys and drift across your monitor or monitors!

Yes, this is pointless.
Yes, that is the entire point.

---

# Features

*Spinning animated forks
*Random fork spawn when pressing keys
*Multi-monitor support
*System tray icon
*Settings menu
*Adjustable settings
*Fork limit to prevent lag
*Adjustable fork size
*Adjustable movement speed
*Adjustable spin speed
*Adjustable spawn chance

---

# Project Structure

```
Fork-Python
│
├── fork.py
├── fork.gif
├── fork.png
├── settings.json
├──pillow-12.1.1-cp313-cp313-win_amd64
├──screeninfo-0.8.1-py3-none-any
├── requirements.txt
└── README.md
```

### File descriptions

| File               | Purpose                   |
| ------------------ | ------------------------- |
| `fork.py`          | Main program              |
| `fork.gif`         | Animated spinning fork    |
| `fork.png`         | System tray + window icon |
| `settings.json`    | Stores user settings      |
| `requirements.txt` | Python libraries needed   |
| `pillow`           |       Requirement!        |
| `screeninfo`       |       Requirement!        |


---

# 📦 Requirements

This project uses **Python 3.13+** and a few libraries.

Exact versions listen in the github files if needed!

Libraries used:

* Pillow – image and GIF handling
* pynput – global keyboard detection
* pystray – system tray icon
* screeninfo – monitor detection

Install them with:

```
pip install -r requirements.txt
```

or

```
python -m pip install -r requirements.txt
```

---

# > Running the Program

Navigate to the project folder:

```
cd Fork-Python
```

Run:

```
python fork.py
```

The program will start in the **system tray** (bottom-right corner of Windows).

You should see a **little fork icon**.

---

# ⚙ Settings

Right click the **tray fork icon** → **Settings**

You can adjust:

| Setting      | What it does                              |
| ------------ | ----------------------------------------- |
| Spawn Chance | How often forks appear when pressing keys |
| Fork Speed   | How fast forks move across the screen     |
| Spin Speed   | How fast the fork animation spins         |
| Fork Size    | Size of the forks                         |

Settings are saved to:

```
settings.json
```

Changes apply **immediately** after pressing **Save Settings**.


# ! Notes

* The program runs **in the background**.
* Forks spawn only when **keyboard input occurs**.
* A fork limit prevents performance issues.

---

# How do i turn off this shit?

Right-click the tray icon and click:

```
Exit
```

---

# ? Possible Future Ideas

Things that could be added later:

* colors
* spoons..

---

# 📜 License

Do whatever you want with it.

Just don't blame me if forks start taking over your desktop.

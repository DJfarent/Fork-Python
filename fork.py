import tkinter as tk
import random
import json
import threading
from PIL import Image, ImageTk, ImageSequence
from screeninfo import get_monitors
from pynput import keyboard
import pystray
from pystray import MenuItem as item

# Load settings
with open("settings.json") as f:
    settings = json.load(f)

SPAWN_CHANCE = settings.get("spawn_chance", 0.02)
FORK_SPEED = settings.get("fork_speed", 8)
FORK_SPIN_SPEED = settings.get("fork_spin_speed", 40)
FORK_SIZE = settings.get("fork_size", 120)
MAX_FORKS = settings.get("max_forks", 15)

active_forks = []

# Detect monitors
monitors = get_monitors()
total_width = max(m.x + m.width for m in monitors)
total_height = max(m.y + m.height for m in monitors)

root = tk.Tk()
root.withdraw()


class Fork:

    def __init__(self):

        if len(active_forks) >= MAX_FORKS:
            return

        self.window = tk.Toplevel()
        self.window.overrideredirect(True)
        self.window.attributes("-topmost", True)

        self.window.configure(bg="white")
        self.window.attributes("-transparentcolor", "white")

        gif = Image.open("fork.gif")

        self.frames = [
            ImageTk.PhotoImage(
                frame.copy().resize((FORK_SIZE, FORK_SIZE))
            )
            for frame in ImageSequence.Iterator(gif)
        ]

        self.label = tk.Label(self.window, bg="white")
        self.label.pack()

        self.frame_index = 0

        self.x = -FORK_SIZE
        self.y = random.randint(50, total_height - FORK_SIZE)

        active_forks.append(self)

        self.animate()
        self.move()

    def animate(self):

        frame = self.frames[self.frame_index]
        self.label.configure(image=frame)

        self.frame_index = (self.frame_index + 1) % len(self.frames)

        self.window.after(FORK_SPIN_SPEED, self.animate)

    def move(self):

        self.x += FORK_SPEED
        self.window.geometry(f"+{self.x}+{self.y}")

        if self.x < total_width + FORK_SIZE:
            self.window.after(16, self.move)
        else:
            self.window.destroy()
            if self in active_forks:
                active_forks.remove(self)


# Keyboard detection
def on_press(key):

    if random.random() < SPAWN_CHANCE:
        root.after(0, Fork)


def start_keyboard():
    listener = keyboard.Listener(on_press=on_press)
    listener.start()


# SETTINGS WINDOW
def open_settings():

    win = tk.Toplevel()
    win.title("Fork Settings")
    win.geometry("400x330")
    win.resizable(False, False)

    icon = tk.PhotoImage(file="fork.png")
    win.iconphoto(False, icon)

    spawn_var = tk.DoubleVar(value=SPAWN_CHANCE)
    speed_var = tk.IntVar(value=FORK_SPEED)
    spin_var = tk.IntVar(value=FORK_SPIN_SPEED)
    size_var = tk.IntVar(value=FORK_SIZE)

    def setting_row(label, var, minv, maxv, res=1):

        frame = tk.Frame(win)
        frame.pack(pady=8)

        tk.Label(frame, text=label, width=18, anchor="w").pack(side="left")

        slider = tk.Scale(
            frame,
            from_=minv,
            to=maxv,
            resolution=res,
            orient="horizontal",
            variable=var,
            length=160
        )
        slider.pack(side="left")

        entry = tk.Entry(frame, textvariable=var, width=6)
        entry.pack(side="left", padx=6)

    setting_row("Spawn Chance", spawn_var, 0, 0.5, 0.01)
    setting_row("Fork Speed", speed_var, 1, 25)
    setting_row("Spin Speed", spin_var, 10, 120)
    setting_row("Fork Size", size_var, 40, 300)

    def save():

        global SPAWN_CHANCE, FORK_SPEED, FORK_SPIN_SPEED, FORK_SIZE

        SPAWN_CHANCE = spawn_var.get()
        FORK_SPEED = speed_var.get()
        FORK_SPIN_SPEED = spin_var.get()
        FORK_SIZE = size_var.get()

        settings["spawn_chance"] = SPAWN_CHANCE
        settings["fork_speed"] = FORK_SPEED
        settings["fork_spin_speed"] = FORK_SPIN_SPEED
        settings["fork_size"] = FORK_SIZE

        with open("settings.json", "w") as f:
            json.dump(settings, f, indent=4)

        win.destroy()

    tk.Button(win, text="Save Settings", command=save).pack(pady=18)


# SYSTEM TRAY
def quit_app(icon, item):
    icon.stop()
    root.quit()


def tray():

    image = Image.open("fork.png")

    menu = (
        item("Settings", lambda icon, item: root.after(0, open_settings)),
        item("Exit", quit_app)
    )

    icon = pystray.Icon("Fork", image, "Floating Fork", menu)
    icon.run()


# Start systems
start_keyboard()

tray_thread = threading.Thread(target=tray)
tray_thread.daemon = True
tray_thread.start()

root.mainloop()
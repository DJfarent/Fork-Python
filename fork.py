import tkinter as tk
from tkinter import ttk
import json
import random
from PIL import Image, ImageTk
from screeninfo import get_monitors

with open("settings.json") as f:
    settings = json.load(f)

monitors = get_monitors()
total_width = max(m.x + m.width for m in monitors)
total_height = max(m.y + m.height for m in monitors)

root = tk.Tk()
root.title("Fork Settings")

spawn_var = tk.DoubleVar(value=settings["spawn_chance"])
speed_var = tk.IntVar(value=settings["fork_speed"])
sound_var = tk.BooleanVar(value=settings["sound_enabled"])


def save_settings():
    settings["spawn_chance"] = spawn_var.get()
    settings["fork_speed"] = speed_var.get()
    settings["sound_enabled"] = sound_var.get()

    with open("settings.json", "w") as f:
        json.dump(settings, f, indent=4)


tabs = ttk.Notebook(root)
tabs.pack(expand=True, fill="both")

general_tab = ttk.Frame(tabs)
fork_tab = ttk.Frame(tabs)

tabs.add(general_tab, text="General")
tabs.add(fork_tab, text="Fork")

tk.Label(general_tab, text="Spawn Chance (0-1)").pack()
tk.Scale(
    general_tab,
    from_=0.0,
    to=100,
    resolution=0.01,
    orient="horizontal",
    variable=spawn_var,
).pack()

tk.Checkbutton(
    general_tab,
    text="Enable Sounds",
    variable=sound_var,
).pack()


tk.Label(fork_tab, text="Fork Speed").pack()
tk.Scale(
    fork_tab,
    from_=1,
    to=10,
    orient="horizontal",
    variable=speed_var,
).pack()

tk.Button(root, text="Save Settings", command=save_settings).pack(pady=10)


class Fork:

    def __init__(self):

        self.window = tk.Toplevel()
        self.window.overrideredirect(True)
        self.window.attributes("-topmost", True)

        self.window.configure(bg="white")
        self.window.attributes("-transparentcolor", "white")

        img = Image.open("fork.gif")
        self.photo = ImageTk.PhotoImage(img)

        label = tk.Label(self.window, image=self.photo, bg="white")
        label.pack()

        self.x = -100
        self.y = random.randint(100, total_height - 200)

        self.move()

    def move(self):

        self.x += speed_var.get()

        self.window.geometry(f"+{self.x}+{self.y}")

        if self.x < total_width + 100:
            self.window.after(20, self.move)
        else:
            self.window.destroy()


def key_pressed(event):

    chance = spawn_var.get()

    if random.random() < chance:
        Fork()


root.bind_all("<Key>", key_pressed)

root.mainloop()
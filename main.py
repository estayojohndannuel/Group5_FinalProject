import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import random

# ==========================================
# GROUP 5 - HOLIDAY ACTIVITY
# MAIN INTERFACE
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

APPLICATIONS = {
    "CALCULATOR": "dev_jamaica.py",
    "TEMPERATURE CONVERTER": "dev_rian.py",
    "NUMBER GAME": "dev_louiege.py",
    "GRADE CHECKER": "dev_heaven.py",
}

# COLORS
RED = "#B22222"
DARK_RED = "#650000"
GREEN = "#145A32"
DARK_GREEN = "#083D24"
GOLD = "#FFD700"
WHITE = "#FFFFFF"
CREAM = "#FFF8E7"
DARK = "#10251A"

root = tk.Tk()
root.title("GROUP 5 | Holiday Activity")
root.geometry("1000x700")
root.minsize(850, 600)
root.configure(bg=DARK_GREEN)

# ==========================================
# BACKGROUND CANVAS
# ==========================================

canvas = tk.Canvas(
    root,
    bg=DARK_GREEN,
    highlightthickness=0
)
canvas.place(x=0, y=0, relwidth=1, relheight=1)

snowflakes = []

def create_snow():
    snowflakes.clear()

    width = max(root.winfo_width(), 1)
    height = max(root.winfo_height(), 1)

    for _ in range(100):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(2, 5)
        speed = random.randint(1, 4)

        snow = canvas.create_oval(
            x, y, x + size, y + size,
            fill=WHITE,
            outline=""
        )

        snowflakes.append((snow, speed))

def animate_snow():
    width = max(root.winfo_width(), 1)
    height = max(root.winfo_height(), 1)

    for snow, speed in snowflakes:
        canvas.move(snow, 0, speed)

        position = canvas.coords(snow)

        if position and position[1] > height:
            x = random.randint(0, width)
            canvas.coords(snow, x, 0, x + 4, 4)

    root.after(40, animate_snow)

# ==========================================
# OPEN APPLICATION FUNCTION
# ==========================================

def find_script(filename):
    search_roots = [
        BASE_DIR,
        os.path.dirname(BASE_DIR),
    ]

    for folder in search_roots:
        if not folder or not os.path.isdir(folder):
            continue

        direct_path = os.path.join(folder, filename)
        if os.path.isfile(direct_path):
            return direct_path

        for entry in os.listdir(folder):
            nested_path = os.path.join(folder, entry, filename)
            if os.path.isfile(nested_path):
                return nested_path

    return None

def launch_app(app_name):
    filename = APPLICATIONS[app_name]
    file_path = find_script(filename)

    if not file_path:
        messagebox.showerror(
            "Application Not Found",
            f"Cannot find this file:\n\n{filename}\n\n"
            f"Main script folder:\n{BASE_DIR}\n\n"
            "Make sure dev_jamiaca.py, dev_rian.py, dev_louiege.py, "
            "and dev_heaven.py are in the same folder as main.py."
        )
        return

    try:
        subprocess.Popen(
            [sys.executable, file_path],
            cwd=os.path.dirname(file_path)
        )
    except Exception as error:
        messagebox.showerror(
            "Launch Error",
            f"Unable to open {app_name}.\n\nError:\n{error}"
        )

# ==========================================
# MAIN CONTENT FRAME
# ==========================================

main_frame = tk.Frame(
    root,
    bg=DARK_GREEN
)
main_frame.place(
    relx=0.5,
    rely=0.5,
    anchor="center",
    relwidth=0.88,
    relheight=0.88
)

# ==========================================
# HEADER
# ==========================================

header = tk.Frame(
    main_frame,
    bg=DARK_GREEN
)
header.pack(fill="x", pady=(15, 5))

title = tk.Label(
    header,
    text="GROUP 5",
    font=("Arial", 38, "bold"),
    fg=GOLD,
    bg=DARK_GREEN
)
title.pack()

subtitle = tk.Label(
    header,
    text="HOLIDAY ACTIVITY SYSTEM",
    font=("Arial", 15, "bold"),
    fg=WHITE,
    bg=DARK_GREEN
)
subtitle.pack(pady=5)

decoration = tk.Label(
    header,
    text="❄  🎄  ❄  🎅  ❄  🎄  ❄",
    font=("Arial", 20),
    fg=GOLD,
    bg=DARK_GREEN
)
decoration.pack(pady=8)

# ==========================================
# APPLICATION BUTTONS
# ==========================================

app_frame = tk.Frame(
    main_frame,
    bg=DARK_GREEN
)
app_frame.pack(
    expand=True,
    fill="both",
    padx=30,
    pady=15
)

def create_app_button(parent, app_title, description, filename, color):
    card = tk.Frame(
        parent,
        bg=CREAM,
        highlightbackground=GOLD,
        highlightthickness=2
    )

    name = tk.Label(
        card,
        text=app_title,
        font=("Arial", 16, "bold"),
        fg=color,
        bg=CREAM
    )
    name.pack(pady=(14, 4))

    desc = tk.Label(
        card,
        text=description,
        font=("Arial", 10),
        fg=DARK,
        bg=CREAM
    )
    desc.pack(pady=2)

    dev_label = tk.Label(
        card,
        text=f"File: {filename}",
        font=("Arial", 9, "italic"),
        fg=DARK,
        bg=CREAM
    )
    dev_label.pack(pady=(0, 6))

    button = tk.Button(
        card,
        text="OPEN APPLICATION",
        font=("Arial", 10, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=GOLD,
        activeforeground=DARK,
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=10,
        command=lambda app=app_title: launch_app(app)
    )
    button.pack(pady=(6, 14))

    for widget in (card, name, desc, dev_label):
        widget.bind(
            "<Button-1>",
            lambda event, app=app_title: launch_app(app)
        )

    return card

# Two-column layout
app_frame.grid_columnconfigure(0, weight=1)
app_frame.grid_columnconfigure(1, weight=1)
app_frame.grid_rowconfigure(0, weight=1)
app_frame.grid_rowconfigure(1, weight=1)

calculator_card = create_app_button(
    app_frame,
    "CALCULATOR",
    "Scientific Calculator",
    APPLICATIONS["CALCULATOR"],
    RED
)
calculator_card.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

temperature_card = create_app_button(
    app_frame,
    "TEMPERATURE CONVERTER",
    "Convert different temperature units",
    APPLICATIONS["TEMPERATURE CONVERTER"],
    GREEN
)
temperature_card.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")

number_card = create_app_button(
    app_frame,
    "NUMBER GAME",
    "Guess the hidden number",
    APPLICATIONS["NUMBER GAME"],
    GREEN
)
number_card.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")

grade_card = create_app_button(
    app_frame,
    "GRADE CHECKER",
    "Check if your grade is passed or failed",
    APPLICATIONS["GRADE CHECKER"],
    RED
)
grade_card.grid(row=1, column=1, padx=15, pady=15, sticky="nsew")

# ==========================================
# FOOTER
# ==========================================

footer = tk.Frame(
    main_frame,
    bg=DARK_GREEN
)
footer.pack(fill="x", pady=(5, 10))

footer_label = tk.Label(
    footer,
    text="GROUP 5 | HOLIDAY ACTIVITY SYSTEM",
    font=("Arial", 11, "bold"),
    fg=GOLD,
    bg=DARK_GREEN
)
footer_label.pack(pady=5)

def exit_application():
    if messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit GROUP 5?"
    ):
        root.destroy()

exit_button = tk.Button(
    footer,
    text="EXIT",
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground=DARK_RED,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=35,
    pady=8,
    command=exit_application
)
exit_button.pack(pady=5)

# ==========================================
# START ANIMATION AND FIX LAYERING
# ==========================================

def start_interface():
    create_snow()
    canvas.lower()
    animate_snow()

root.after(200, start_interface)

root.mainloop()
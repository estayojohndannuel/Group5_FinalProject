import tkinter as tk
from tkinter import ttk
import math
import random


# =========================================================
# GROUP 5 CHRISTMAS TEMPERATURE CONVERTER
# =========================================================


root = tk.Tk()
root.title("GROUP_5 | Christmas Temperature Converter")
root.geometry("1200x850")
root.minsize(950, 700)
root.configure(bg="#790E19")


# =========================================================
# COLORS
# =========================================================


RED = "#A51F32"
DARK_RED = "#8B1728"
GREEN = "#176B45"
DARK_GREEN = "#103D2B"
SCI_GREEN = "#245B40"
FUNCTION_GREEN = "#1C5038"
BUTTON_GREEN = "#174C37"
WHITE = "#FFFFFF"
GOLD = "#B8860B"
DISPLAY_BG = "#10271D"


# =========================================================
# CHRISTMAS BACKGROUND
# =========================================================


canvas = tk.Canvas(
   root,
   highlightthickness=0,
   bd=0,
   bg="#790E19"
)


canvas.place(
   x=0,
   y=0,
   relwidth=1,
   relheight=1
)


rng = random.Random(15)




def draw_needle(x, y, angle, length, color):


   x2 = x + math.cos(angle) * length
   y2 = y + math.sin(angle) * length


   canvas.create_line(
       x, y, x2, y2,
       fill=color,
       width=2,
       tags="background"
   )




def draw_branch(x1, y1, x2, y2, thickness=5):


   canvas.create_line(
       x1, y1, x2, y2,
       fill="#12351F",
       width=thickness,
       smooth=True,
       tags="background"
   )


   dx = x2 - x1
   dy = y2 - y1


   length = math.hypot(dx, dy)


   if length == 0:
       return


   angle = math.atan2(dy, dx)
   count = max(1, int(length / 9))


   for i in range(count + 1):


       t = i / count


       x = x1 + dx * t
       y = y1 + dy * t


       for side in [-1, 1]:


           draw_needle(
               x,
               y,
               angle + side * 0.85,
               rng.randint(12, 23),
               rng.choice([
                   "#0A321F",
                   "#10452B",
                   "#155634",
                   "#1D6039",
                   "#286B40"
               ])
           )




def draw_ornament(x, y, radius, color):


   # Hanging string
   canvas.create_line(
       x, 0,
       x, y - radius,
       fill=GOLD,
       width=2,
       tags="background"
   )


   # Ornament holder
   canvas.create_rectangle(
       x - 5,
       y - radius - 7,
       x + 5,
       y - radius,
       fill=GOLD,
       outline="#FFE5A0",
       tags="background"
   )


   # Christmas ball
   canvas.create_oval(
       x - radius,
       y - radius,
       x + radius,
       y + radius,
       fill=color,
       outline="#FFE5A0",
       width=3,
       tags="background"
   )


   # Decorative reflection
   canvas.create_arc(
       x - radius * 0.78,
       y - radius * 0.45,
       x + radius * 0.78,
       y + radius * 0.45,
       start=0,
       extent=180,
       style=tk.ARC,
       outline="#FFE5A0",
       width=3,
       tags="background"
   )


   canvas.create_oval(
       x - radius * 0.55,
       y - radius * 0.65,
       x - radius * 0.15,
       y - radius * 0.25,
       fill="#FFF0C2",
       outline="",
       tags="background"
   )




def draw_background(event=None):


   width = canvas.winfo_width()
   height = canvas.winfo_height()


   if width < 2 or height < 2:
       return


   canvas.delete("background")


   # Burgundy background
   canvas.create_rectangle(
       0, 0, width, height,
       fill="#790E19",
       outline="",
       tags="background"
   )


   # Top decoration
   canvas.create_rectangle(
       0, 0, width, 110,
       fill="#500A13",
       outline="",
       tags="background"
   )


   # Christmas garland
   draw_branch(
       -30, 15,
       width * 0.5, 55,
       10
   )


   draw_branch(
       width * 0.45, 55,
       width + 30, 15,
       10
   )


   # Hanging pine branches
   for position in [
       0.05, 0.15, 0.26, 0.38,
       0.50, 0.62, 0.74, 0.86, 0.97
   ]:


       x = int(width * position)
       drop = rng.randint(35, 80)


       draw_branch(
           x, 15,
           x - 30, drop,
           5
       )


       draw_branch(
           x, 15,
           x + 35, drop - 5,
           5
       )


   # Red berries
   for i in range(65):


       x = rng.randint(0, width)
       y = rng.randint(5, 85)
       radius = rng.randint(2, 4)


       canvas.create_oval(
           x - radius,
           y - radius,
           x + radius,
           y + radius,
           fill="#D91E35",
           outline="#760A17",
           tags="background"
       )


   # Christmas ornaments
   ornaments = [
       (0.08, 78, 22, "#B51F2E"),
       (0.17, 85, 19, "#D6A64B"),
       (0.36, 82, 25, "#D6A64B"),
       (0.53, 70, 18, "#B51F2E"),
       (0.66, 84, 22, "#D6A64B"),
       (0.77, 68, 25, "#B51F2E"),
       (0.89, 82, 20, "#D6A64B"),
       (0.96, 78, 18, "#B51F2E")
   ]


   for position, y, radius, color in ornaments:


       draw_ornament(
           int(width * position),
           y,
           radius,
           color
       )


   canvas.tag_lower("background")




canvas.bind("<Configure>", draw_background)


# =========================================================
# ANIMATED SNOW
# =========================================================


snowflakes = []


for i in range(110):


   x = random.randint(0, 1200)
   y = random.randint(0, 850)
   size = random.randint(2, 5)


   snow_id = canvas.create_oval(
       x, y,
       x + size, y + size,
       fill=WHITE,
       outline="",
       tags="snow"
   )


   snowflakes.append({
       "id": snow_id,
       "x": x,
       "y": y,
       "speed": random.randint(1, 3),
       "size": size
   })




def animate_snow():


   width = canvas.winfo_width()
   height = canvas.winfo_height()


   for flake in snowflakes:


       flake["x"] += random.choice([-1, 0, 1])
       flake["y"] += flake["speed"]


       if flake["y"] > height:


           flake["y"] = -10


           flake["x"] = random.randint(
               0, max(width, 1)
           )


       x = flake["x"]
       y = flake["y"]
       size = flake["size"]


       canvas.coords(
           flake["id"],
           x, y,
           x + size, y + size
       )


   root.after(40, animate_snow)




# =========================================================
# TEMPERATURE CONVERSION FUNCTIONS
# =========================================================


UNITS = [
   "Celsius (°C)",
   "Fahrenheit (°F)",
   "Kelvin (K)",
   "Rankine (°R)",
   "Réaumur (°Ré)"
]




# Convert every unit to Kelvin first.
# Then convert Kelvin to the selected target unit.


def to_kelvin(value, unit):


   if unit == "Celsius (°C)":
       return value + 273.15


   elif unit == "Fahrenheit (°F)":
       return (value - 32) * 5 / 9 + 273.15


   elif unit == "Kelvin (K)":
       return value


   elif unit == "Rankine (°R)":
       return value * 5 / 9


   elif unit == "Réaumur (°Ré)":
       return value * 1.25 + 273.15


   raise ValueError("Unsupported temperature unit")




def from_kelvin(kelvin, unit):


   if unit == "Celsius (°C)":
       return kelvin - 273.15


   elif unit == "Fahrenheit (°F)":
       return (kelvin - 273.15) * 9 / 5 + 32


   elif unit == "Kelvin (K)":
       return kelvin


   elif unit == "Rankine (°R)":
       return kelvin * 9 / 5


   elif unit == "Réaumur (°Ré)":
       return (kelvin - 273.15) * 0.8


   raise ValueError("Unsupported temperature unit")




# =========================================================
# CONVERSION FORMULAS
# =========================================================


def get_formula(source, target):


   formulas = {


       ("Celsius (°C)", "Fahrenheit (°F)"):
           "°F = (°C × 9/5) + 32",


       ("Fahrenheit (°F)", "Celsius (°C)"):
           "°C = (°F - 32) × 5/9",


       ("Celsius (°C)", "Kelvin (K)"):
           "K = °C + 273.15",


       ("Kelvin (K)", "Celsius (°C)"):
           "°C = K - 273.15",


       ("Fahrenheit (°F)", "Kelvin (K)"):
           "K = (°F - 32) × 5/9 + 273.15",


       ("Kelvin (K)", "Fahrenheit (°F)"):
           "°F = (K - 273.15) × 9/5 + 32",


       ("Celsius (°C)", "Rankine (°R)"):
           "°R = (°C + 273.15) × 9/5",


       ("Celsius (°C)", "Réaumur (°Ré)"):
           "°Ré = °C × 4/5",


       ("Réaumur (°Ré)", "Celsius (°C)"):
           "°C = °Ré × 5/4"
   }


   return formulas.get(
       (source, target),
       "Convert through Kelvin (K) as the base unit."
   )




# =========================================================
# MAIN CONVERTER FUNCTIONS
# =========================================================


def convert():


   try:


       raw_value = input_entry.get().strip()


       if not raw_value:
           raise ValueError("Please enter a temperature.")


       value = float(raw_value)


       if not math.isfinite(value):
           raise ValueError("Please enter a valid number.")


       source = from_unit.get()
       target = to_unit.get()


       kelvin = to_kelvin(value, source)


       # Absolute zero validation
       if kelvin < 0:
           raise ValueError(
               "Temperature cannot be below absolute zero!"
           )


       result = from_kelvin(kelvin, target)


       if abs(result) < 1e-12:
           result = 0.0


       result_text = f"{result:,.6f}".rstrip("0").rstrip(".")


       if result_text == "-0":
           result_text = "0"


       result_var.set(result_text)


       formula = get_formula(source, target)


       formula_label.config(
           text=f"FORMULA: {formula}"
       )


       status_label.config(
           text="✓ Conversion successful!",
           fg="#D7FFD9"
       )


       # Show conversion details
       details_label.config(
           text=(
               f"{value:g} {unit_symbol(source)}"
               f" = {result_text} {unit_symbol(target)}"
           )
       )


   except ValueError as error:


       result_var.set("")


       details_label.config(
           text="No conversion result"
       )


       formula_label.config(
           text="FORMULA: Waiting for conversion"
       )


       status_label.config(
           text=f"⚠ {error}",
           fg="#FFD0D0"
       )


   except Exception:


       result_var.set("")


       status_label.config(
           text="⚠ Something went wrong.",
           fg="#FFD0D0"
       )




def unit_symbol(unit):


   symbols = {
       "Celsius (°C)": "°C",
       "Fahrenheit (°F)": "°F",
       "Kelvin (K)": "K",
       "Rankine (°R)": "°R",
       "Réaumur (°Ré)": "°Ré"
   }


   return symbols[unit]




def swap_units():


   old_source = from_unit.get()
   old_target = to_unit.get()


   from_unit.set(old_target)
   to_unit.set(old_source)


   status_label.config(
       text="↔ Temperature units swapped!",
       fg=WHITE
   )


   if input_entry.get().strip():
       convert()




def clear_all():


   input_entry.delete(0, tk.END)


   result_var.set("")


   details_label.config(
       text="Your converted temperature will appear here."
   )


   formula_label.config(
       text="FORMULA: Waiting for conversion"
   )


   status_label.config(
       text="❄ Ready for conversion!",
       fg=WHITE
   )




# =========================================================
# MAIN PANEL
# =========================================================


panel = tk.Frame(
   root,
   bg=GREEN,
   padx=25,
   pady=15,
   highlightthickness=2,
   highlightbackground=GOLD
)


panel.place(
   relx=0.5,
   rely=0.56,
   relwidth=0.91,
   relheight=0.82,
   anchor="center"
)


panel.grid_columnconfigure(0, weight=1)


# =========================================================
# HEADER
# =========================================================


header = tk.Frame(
   panel,
   bg=GREEN
)


header.grid(
   row=0,
   column=0,
   sticky="ew"
)


tk.Label(
   header,
       text="🎄 GROUP_5 🎄",
   font=("Georgia", 30, "bold"),
   bg=GREEN,
   fg=WHITE
).pack()


tk.Label(
   header,
   text="✦ CHRISTMAS TEMPERATURE CONVERTER ✦",
   font=("Georgia", 13, "bold"),
   bg=GREEN,
   fg=GOLD
).pack(pady=(0, 12))




# =========================================================
# TEMPERATURE ICON
# =========================================================


tk.Label(
   panel,
   text="🌡️",
   font=("Segoe UI Emoji", 43),
   bg=GREEN,
   fg=WHITE
).grid(
   row=1,
   column=0,
   pady=5
)




# =========================================================
# INPUT SECTION
# =========================================================


input_section = tk.Frame(
   panel,
   bg=GREEN
)


input_section.grid(
   row=2,
   column=0,
   sticky="ew",
   padx=30,
   pady=8
)


input_section.grid_columnconfigure(0, weight=1)


tk.Label(
   input_section,
   text="ENTER TEMPERATURE",
   font=("Georgia", 13, "bold"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=0,
   column=0,
   sticky="w",
   pady=5
)


input_entry = tk.Entry(
   input_section,
   font=("Consolas", 24, "bold"),
   bg=DISPLAY_BG,
   fg="#B8FFD0",
   insertbackground=WHITE,
   justify="center",
   relief="flat",
   bd=0
)


input_entry.grid(
   row=1,
   column=0,
   sticky="ew",
   ipady=12
)




# =========================================================
# UNIT SELECTION
# =========================================================


unit_section = tk.Frame(
   panel,
   bg=GREEN
)


unit_section.grid(
   row=3,
   column=0,
   sticky="ew",
   padx=30,
   pady=12
)


unit_section.grid_columnconfigure(0, weight=1)
unit_section.grid_columnconfigure(2, weight=1)


from_unit = tk.StringVar(
   value="Celsius (°C)"
)


to_unit = tk.StringVar(
   value="Fahrenheit (°F)"
)


tk.Label(
   unit_section,
   text="FROM",
   font=("Georgia", 12, "bold"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=0,
   column=0,
   sticky="w",
   pady=5
)


tk.Label(
   unit_section,
   text="TO",
   font=("Georgia", 12, "bold"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=0,
   column=2,
   sticky="w",
   pady=5
)




style = ttk.Style()


style.theme_use("clam")


style.configure(
   "Christmas.TCombobox",
   fieldbackground=DISPLAY_BG,
   background=SCI_GREEN,
   foreground=WHITE,
   arrowcolor=WHITE,
   bordercolor=GOLD,
   lightcolor=GOLD,
   darkcolor=GOLD,
   padding=10,
   font=("Georgia", 11, "bold")
)


style.map(
   "Christmas.TCombobox",
   fieldbackground=[
       ("readonly", DISPLAY_BG)
   ],
   foreground=[
       ("readonly", WHITE)
   ],
   selectbackground=[
       ("readonly", DISPLAY_BG)
   ],
   selectforeground=[
       ("readonly", WHITE)
   ]
)




from_combo = ttk.Combobox(
   unit_section,
   textvariable=from_unit,
   values=UNITS,
   state="readonly",
   style="Christmas.TCombobox",
   font=("Georgia", 11)
)


from_combo.grid(
   row=1,
   column=0,
   sticky="ew",
   ipady=5,
   padx=(0, 10)
)




swap_button = tk.Button(
   unit_section,
   text="⇄",
   command=swap_units,
   font=("Georgia", 20, "bold"),
   bg=GOLD,
   fg=WHITE,
   activebackground="#D9A62E",
   activeforeground=WHITE,
   relief="flat",
   cursor="hand2",
   width=3
)


swap_button.grid(
   row=1,
   column=1,
   padx=8
)




to_combo = ttk.Combobox(
   unit_section,
   textvariable=to_unit,
   values=UNITS,
   state="readonly",
   style="Christmas.TCombobox",
   font=("Georgia", 11)
)


to_combo.grid(
   row=1,
   column=2,
   sticky="ew",
   ipady=5,
   padx=(10, 0)
)




# =========================================================
# CONVERT BUTTON
# =========================================================


convert_button = tk.Button(
   panel,
   text="❄ CONVERT TEMPERATURE ❄",
   command=convert,
   font=("Georgia", 15, "bold"),
   bg=RED,
   fg=WHITE,
   activebackground="#D94B5C",
   activeforeground=WHITE,
   relief="flat",
   bd=0,
   cursor="hand2",
   height=2
)


convert_button.grid(
   row=4,
   column=0,
   sticky="ew",
   padx=30,
   pady=12
)




# =========================================================
# RESULT SECTION
# =========================================================


result_section = tk.Frame(
   panel,
   bg=DISPLAY_BG,
   highlightthickness=2,
   highlightbackground=GOLD,
   padx=15,
   pady=12
)


result_section.grid(
   row=5,
   column=0,
   sticky="ew",
   padx=30,
   pady=8
)


tk.Label(
   result_section,
   text="CONVERTED TEMPERATURE",
   font=("Georgia", 12, "bold"),
   bg=DISPLAY_BG,
   fg=GOLD
).pack(pady=5)


result_var = tk.StringVar()


result_display = tk.Label(
   result_section,
   textvariable=result_var,
   font=("Consolas", 30, "bold"),
   bg=DISPLAY_BG,
   fg="#B8FFD0"
)


result_display.pack(pady=8)


details_label = tk.Label(
   result_section,
   text="Your converted temperature will appear here.",
   font=("Georgia", 12, "bold"),
   bg=DISPLAY_BG,
   fg=WHITE,
   wraplength=750
)


details_label.pack(pady=5)




# =========================================================
# FORMULA SECTION
# =========================================================


formula_label = tk.Label(
   panel,
   text="FORMULA: Waiting for conversion",
   font=("Georgia", 11, "bold"),
   bg=GREEN,
   fg=GOLD,
   wraplength=850
)


formula_label.grid(
   row=6,
   column=0,
   pady=8
)




# =========================================================
# CONTROL BUTTONS
# =========================================================


control_frame = tk.Frame(
   panel,
   bg=GREEN
)


control_frame.grid(
   row=7,
   column=0,
   sticky="ew",
   padx=30,
   pady=8
)


for col in range(2):


   control_frame.grid_columnconfigure(
       col,
       weight=1
   )




tk.Button(
   control_frame,
   text="🎁 CLEAR",
   command=clear_all,
   font=("Georgia", 13, "bold"),
   bg=DARK_RED,
   fg=WHITE,
   activebackground=RED,
   activeforeground=WHITE,
   relief="flat",
   cursor="hand2",
   height=2
).grid(
   row=0,
   column=0,
   sticky="ew",
   padx=5
)




tk.Button(
   control_frame,
   text="⇄ SWAP UNITS",
   command=swap_units,
   font=("Georgia", 13, "bold"),
   bg=SCI_GREEN,
   fg=WHITE,
   activebackground=FUNCTION_GREEN,
   activeforeground=WHITE,
   relief="flat",
   cursor="hand2",
   height=2
).grid(
   row=0,
   column=1,
   sticky="ew",
   padx=5
)




# =========================================================
# STATUS
# =========================================================


status_label = tk.Label(
   panel,
   text="❄ Ready for conversion!",
   font=("Georgia", 11, "bold"),
   bg=GREEN,
   fg=WHITE
)


status_label.grid(
   row=8,
   column=0,
   pady=5
)




# =========================================================
# FOOTER
# =========================================================


tk.Label(
   panel,
   text="🎅 Merry Christmas & Happy Converting! 🎄",
   font=("Georgia", 11, "italic"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=9,
   column=0,
   pady=5
)




# =========================================================
# KEYBOARD SHORTCUTS
# =========================================================


root.bind(
   "<Return>",
   lambda event: convert()
)


root.bind(
   "<Escape>",
   lambda event: clear_all()
)


input_entry.focus_set()




# =========================================================
# START APPLICATION
# =========================================================


draw_background()
animate_snow()


root.mainloop()
import tkinter as tk
from tkinter import messagebox
import random
import math


# =========================================================
# Group_5 CHRISTMAS GRADE CHECKER
# =========================================================


root = tk.Tk()
root.title("Group_5 | Christmas Grade Checker")
root.geometry("1100x750")
root.minsize(850, 650)
root.configure(bg="#790E19")


# =========================================================
# COLORS
# =========================================================


RED = "#A51F32"
DARK_RED = "#8B1728"
GREEN = "#176B45"
DARK_GREEN = "#103D2B"
SCI_GREEN = "#245B40"
WHITE = "#FFFFFF"
GOLD = "#B8860B"
DISPLAY_BG = "#10271D"
LIGHT_GREEN = "#B8FFD0"


PASSING_GRADE = 75


# =========================================================
# CHRISTMAS BACKGROUND
# =========================================================


canvas = tk.Canvas(
   root,
   highlightthickness=0,
   bd=0,
   bg="#790E19"
)


canvas.place(x=0, y=0, relwidth=1, relheight=1)


rng = random.Random(15)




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
           needle_angle = angle + side * 0.85
           end_x = x + math.cos(needle_angle) * 18
           end_y = y + math.sin(needle_angle) * 18


           canvas.create_line(
               x, y, end_x, end_y,
               fill=rng.choice([
                   "#0A321F",
                   "#10452B",
                   "#155634",
                   "#1D6039",
                   "#286B40"
               ]),
               width=2,
               tags="background"
           )




def draw_ornament(x, y, radius, color):
   canvas.create_line(
       x, 0, x, y - radius,
       fill=GOLD,
       width=2,
       tags="background"
   )


   canvas.create_rectangle(
       x - 5, y - radius - 7,
       x + 5, y - radius,
       fill=GOLD,
       outline="#FFE5A0",
       tags="background"
   )


   canvas.create_oval(
       x - radius, y - radius,
       x + radius, y + radius,
       fill=color,
       outline="#FFE5A0",
       width=3,
       tags="background"
   )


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


   canvas.create_rectangle(
       0, 0, width, height,
       fill="#790E19",
       outline="",
       tags="background"
   )


   canvas.create_rectangle(
       0, 0, width, 110,
       fill="#500A13",
       outline="",
       tags="background"
   )


   draw_branch(-30, 15, width * 0.5, 55, 10)
   draw_branch(width * 0.45, 55, width + 30, 15, 10)


   for position in [
       0.05, 0.15, 0.26, 0.38,
       0.50, 0.62, 0.74, 0.86, 0.97
   ]:
       x = int(width * position)
       drop = rng.randint(35, 80)


       draw_branch(x, 15, x - 30, drop, 5)
       draw_branch(x, 15, x + 35, drop - 5, 5)


   for i in range(65):
       x = rng.randint(0, width)
       y = rng.randint(5, 85)
       radius = rng.randint(2, 4)


       canvas.create_oval(
           x - radius, y - radius,
           x + radius, y + radius,
           fill="#D91E35",
           outline="#760A17",
           tags="background"
       )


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


for i in range(100):
   x = random.randint(0, 1100)
   y = random.randint(0, 750)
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
           flake["x"] = random.randint(0, max(width, 1))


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
# CHECK GRADE FUNCTION
# =========================================================


def check_grade(event=None):
   grade_text = grade_entry.get().strip()


   if not grade_text:
       result_label.config(
           text="PLEASE ENTER A GRADE!",
           fg="#FFD27F"
       )
       description_label.config(
           text="The input box is empty."
       )
       return


   try:
       grade = float(grade_text)


   except ValueError:
       result_label.config(
           text="INVALID INPUT!",
           fg="#FF7777"
       )
       description_label.config(
           text="Please enter numbers only."
       )
       return


   if not 0 <= grade <= 100:
       result_label.config(
           text="INVALID GRADE!",
           fg="#FF7777"
       )
       description_label.config(
           text="Grade must be between 0 and 100."
       )
       return


   if grade >= PASSING_GRADE:
       result_label.config(
           text="✓ PASSED!",
           fg=LIGHT_GREEN
       )


       description_label.config(
           text=f"Congratulations! Your grade is {grade:g}."
       )


   else:
       result_label.config(
           text="✗ FAILED!",
           fg="#FF7777"
       )


       description_label.config(
           text=f"Your grade is {grade:g}. Keep studying and try again!"
       )




# =========================================================
# CLEAR FUNCTION
# =========================================================


def clear_grade():
   grade_entry.delete(0, tk.END)


   result_label.config(
       text="WAITING FOR GRADE...",
       fg=WHITE
   )


   description_label.config(
       text="Enter your numerical grade to check your result."
   )


   grade_entry.focus_set()




# =========================================================
# MAIN PANEL
# =========================================================


panel = tk.Frame(
   root,
   bg=GREEN,
   padx=30,
   pady=20,
   highlightthickness=2,
   highlightbackground=GOLD
)


panel.place(
   relx=0.5,
   rely=0.57,
   relwidth=0.88,
   relheight=0.82,
   anchor="center"
)


panel.grid_columnconfigure(0, weight=1)


# =========================================================
# HEADER
# =========================================================


tk.Label(
   panel,
   text="🎄 GROUP_5 🎄",
   font=("Georgia", 32, "bold"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=0,
   column=0,
   pady=(5, 0)
)


tk.Label(
   panel,
   text="✦ CHRISTMAS GRADE CHECKER ✦",
   font=("Georgia", 17, "bold"),
   bg=GREEN,
   fg=GOLD
).grid(
   row=1,
   column=0,
   pady=5
)


tk.Label(
   panel,
   text="Check whether your grade is passing or failing!",
   font=("Georgia", 11, "italic"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=2,
   column=0,
   pady=(0, 15)
)


# =========================================================
# GRADE INPUT
# =========================================================


tk.Label(
   panel,
   text="ENTER YOUR GRADE",
   font=("Georgia", 15, "bold"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=3,
   column=0,
   pady=8
)


grade_entry = tk.Entry(
   panel,
   font=("Consolas", 28, "bold"),
   bg=DISPLAY_BG,
   fg=LIGHT_GREEN,
   insertbackground=WHITE,
   justify="center",
   relief="flat",
   bd=0
)


grade_entry.grid(
   row=4,
   column=0,
   sticky="ew",
   padx=45,
   ipady=15,
   pady=5
)


# =========================================================
# PASSING GRADE INFORMATION
# =========================================================


tk.Label(
   panel,
   text="PASSING GRADE: 75",
   font=("Georgia", 13, "bold"),
   bg=GREEN,
   fg=GOLD
).grid(
   row=5,
   column=0,
   pady=10
)


# =========================================================
# CHECK BUTTON
# =========================================================


check_button = tk.Button(
   panel,
   text="❄ CHECK GRADE ❄",
   command=check_grade,
   font=("Georgia", 16, "bold"),
   bg=RED,
   fg=WHITE,
   activebackground="#D94B5C",
   activeforeground=WHITE,
   relief="flat",
   cursor="hand2",
   height=2
)


check_button.grid(
   row=6,
   column=0,
   sticky="ew",
   padx=45,
   pady=10
)


# =========================================================
# RESULT DISPLAY
# =========================================================


result_frame = tk.Frame(
   panel,
   bg=DISPLAY_BG,
   highlightthickness=2,
   highlightbackground=GOLD,
   padx=15,
   pady=20
)


result_frame.grid(
   row=7,
   column=0,
   sticky="ew",
   padx=45,
   pady=10
)


tk.Label(
   result_frame,
   text="🎁 YOUR RESULT 🎁",
   font=("Georgia", 14, "bold"),
   bg=DISPLAY_BG,
   fg=GOLD
).pack(pady=5)


result_label = tk.Label(
   result_frame,
   text="WAITING FOR GRADE...",
   font=("Georgia", 26, "bold"),
   bg=DISPLAY_BG,
   fg=WHITE
)


result_label.pack(pady=8)


description_label = tk.Label(
   result_frame,
   text="Enter your numerical grade to check your result.",
   font=("Georgia", 11),
   bg=DISPLAY_BG,
   fg=WHITE,
   wraplength=700
)


description_label.pack(pady=5)


# =========================================================
# CLEAR BUTTON
# =========================================================


clear_button = tk.Button(
   panel,
   text="🗑 CLEAR",
   command=clear_grade,
   font=("Georgia", 13, "bold"),
   bg=DARK_RED,
   fg=WHITE,
   activebackground=RED,
   activeforeground=WHITE,
   relief="flat",
   cursor="hand2",
   height=2
)


clear_button.grid(
   row=8,
   column=0,
   sticky="ew",
   padx=45,
   pady=10
)


# =========================================================
# FOOTER
# =========================================================


tk.Label(
   panel,
   text="🎅 Merry Christmas & Keep Learning! 🎄",
   font=("Georgia", 11, "italic"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=9,
   column=0,
   pady=8
)


# =========================================================
# KEYBOARD SHORTCUTS
# =========================================================


root.bind(
   "<Return>",
   check_grade
)


root.bind(
   "<Escape>",
   lambda event: clear_grade()
)


# =========================================================
# START APPLICATION
# =========================================================


draw_background()
animate_snow()


grade_entry.focus_set()


root.mainloop()

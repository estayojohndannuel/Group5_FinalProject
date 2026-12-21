import tkinter as tk
from tkinter import ttk
import random
import math


# =========================================================
# Group_5 CHRISTMAS NUMBER GUESSING GAME
# =========================================================


root = tk.Tk()
root.title("Group_5 | Christmas Number Game")
root.geometry("1200x850")
root.minsize(950, 700)
root.configure(bg="#790E19")


# =========================================================
# COLORS - SAME AS DANNUEL CALCULATOR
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


   # Reflection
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


   # Top Christmas decoration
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
# GAME VARIABLES
# =========================================================


secret_number = 0
attempts = 0
game_over = False
guess_history = []


difficulty = tk.StringVar(value="Medium")


# =========================================================
# GAME FUNCTIONS
# =========================================================


def get_range():


   selected = difficulty.get()


   if selected == "Easy":
       return 1, 50


   elif selected == "Medium":
       return 1, 100


   elif selected == "Hard":
       return 1, 500


   return 1, 100




def update_range_label():


   low, high = get_range()


   range_label.config(
       text=f"GUESS A NUMBER BETWEEN {low} AND {high}"
   )




def new_game():


   global secret_number, attempts
   global game_over, guess_history


   low, high = get_range()


   secret_number = random.randint(low, high)


   attempts = 0
   game_over = False
   guess_history = []


   guess_entry.config(state="normal")
   guess_entry.delete(0, tk.END)


   attempts_label.config(
       text="ATTEMPTS: 0"
   )


   result_label.config(
       text="❄ Your Christmas challenge begins!",
       fg=WHITE
   )


   history_label.config(
       text="No guesses yet."
   )


   update_range_label()


   guess_entry.focus_set()




def clear_guess():


   guess_entry.delete(0, tk.END)


   result_label.config(
       text="❄ Enter a new guess!",
       fg=WHITE
   )


   guess_entry.focus_set()




def check_guess(event=None):


   global attempts, game_over


   if game_over:
       return


   user_input = guess_entry.get().strip()


   if not user_input:


       result_label.config(
           text="⚠ Please enter a number!",
           fg="#FFD0D0"
       )


       return


   try:


       guess = int(user_input)


   except ValueError:


       result_label.config(
           text="⚠ Enter a whole number only!",
           fg="#FFD0D0"
       )


       return


   low, high = get_range()


   if guess < low or guess > high:


       result_label.config(
           text=f"⚠ Enter a number from {low} to {high}!",
           fg="#FFD0D0"
       )


       return


   attempts += 1


   attempts_label.config(
       text=f"ATTEMPTS: {attempts}"
   )


   guess_history.append(guess)


   history_label.config(
       text="Your guesses: " + ", ".join(
           str(number) for number in guess_history
       )
   )


   if guess < secret_number:


       result_label.config(
           text="📈 TOO LOW! Try a HIGHER number!",
           fg="#FFD27F"
       )


   elif guess > secret_number:


       result_label.config(
           text="📉 TOO HIGH! Try a LOWER number!",
           fg="#FFD27F"
       )


   else:


       game_over = True


       result_label.config(
           text=f"🎉 CORRECT! You found {secret_number}!",
           fg="#B8FFD0"
       )


       guess_entry.config(state="disabled")


       history_label.config(
           text=(
               f"🎁 You guessed the number in "
               f"{attempts} attempt(s)!"
           )
       )


       return


   guess_entry.delete(0, tk.END)
   guess_entry.focus_set()




def change_difficulty(event=None):


   new_game()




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
   text="✦ CHRISTMAS NUMBER GUESSING GAME ✦",
   font=("Georgia", 13, "bold"),
   bg=GREEN,
   fg=GOLD
).pack(pady=(0, 8))




# =========================================================
# GAME ICON
# =========================================================


tk.Label(
   panel,
   text="🎁",
   font=("Segoe UI Emoji", 48),
   bg=GREEN,
   fg=WHITE
).grid(
   row=1,
   column=0,
   pady=5
)




# =========================================================
# DIFFICULTY SECTION
# =========================================================


difficulty_frame = tk.Frame(
   panel,
   bg=GREEN
)


difficulty_frame.grid(
   row=2,
   column=0,
   sticky="ew",
   padx=35,
   pady=8
)


difficulty_frame.grid_columnconfigure(0, weight=1)


tk.Label(
   difficulty_frame,
   text="SELECT DIFFICULTY",
   font=("Georgia", 12, "bold"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=0,
   column=0,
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
   font=("Georgia", 12, "bold")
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


difficulty_combo = ttk.Combobox(
   difficulty_frame,
   textvariable=difficulty,
   values=["Easy", "Medium", "Hard"],
   state="readonly",
   style="Christmas.TCombobox",
   font=("Georgia", 12)
)


difficulty_combo.grid(
   row=1,
   column=0,
   sticky="ew",
   ipady=5
)


difficulty_combo.bind(
   "<<ComboboxSelected>>",
   change_difficulty
)




# =========================================================
# NUMBER RANGE
# =========================================================


range_label = tk.Label(
   panel,
   text="GUESS A NUMBER BETWEEN 1 AND 100",
   font=("Georgia", 14, "bold"),
   bg=GREEN,
   fg=GOLD
)


range_label.grid(
   row=3,
   column=0,
   pady=12
)




# =========================================================
# GUESS INPUT
# =========================================================


input_frame = tk.Frame(
   panel,
   bg=GREEN
)


input_frame.grid(
   row=4,
   column=0,
   sticky="ew",
   padx=35,
   pady=5
)


input_frame.grid_columnconfigure(0, weight=1)


guess_entry = tk.Entry(
   input_frame,
   font=("Consolas", 26, "bold"),
   bg=DISPLAY_BG,
   fg="#B8FFD0",
   insertbackground=WHITE,
   justify="center",
   relief="flat",
   bd=0
)


guess_entry.grid(
   row=0,
   column=0,
   sticky="ew",
   ipady=13
)




# =========================================================
# ATTEMPTS COUNTER
# =========================================================


attempts_label = tk.Label(
   panel,
   text="ATTEMPTS: 0",
   font=("Georgia", 14, "bold"),
   bg=GREEN,
   fg=WHITE
)


attempts_label.grid(
   row=5,
   column=0,
   pady=12
)




# =========================================================
# CHECK GUESS BUTTON
# =========================================================


guess_button = tk.Button(
   panel,
   text="❄ SUBMIT GUESS ❄",
   command=check_guess,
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


guess_button.grid(
   row=6,
   column=0,
   sticky="ew",
   padx=35,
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
   pady=15
)


result_frame.grid(
   row=7,
   column=0,
   sticky="ew",
   padx=35,
   pady=8
)


result_label = tk.Label(
   result_frame,
   text="❄ Your Christmas challenge begins!",
   font=("Georgia", 14, "bold"),
   bg=DISPLAY_BG,
   fg=WHITE,
   wraplength=750
)


result_label.pack(
   pady=8
)




# =========================================================
# GUESS HISTORY
# =========================================================


history_label = tk.Label(
   panel,
   text="No guesses yet.",
   font=("Georgia", 11, "bold"),
   bg=GREEN,
   fg=GOLD,
   wraplength=850
)


history_label.grid(
   row=8,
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
   row=9,
   column=0,
   sticky="ew",
   padx=35,
   pady=8
)


control_frame.grid_columnconfigure(0, weight=1)
control_frame.grid_columnconfigure(1, weight=1)




tk.Button(
   control_frame,
   text="🎁 NEW GAME",
   command=new_game,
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
   column=0,
   sticky="ew",
   padx=5
)




tk.Button(
   control_frame,
   text="🗑 CLEAR",
   command=clear_guess,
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
   column=1,
   sticky="ew",
   padx=5
)




# =========================================================
# STATUS / FOOTER
# =========================================================


tk.Label(
   panel,
   text="🎅 Merry Christmas & Happy Gaming! 🎄",
   font=("Georgia", 11, "italic"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=10,
   column=0,
   pady=8
)




# =========================================================
# KEYBOARD SHORTCUTS
# =========================================================


root.bind(
   "<Return>",
   check_guess
)


root.bind(
   "<Escape>",
   lambda event: clear_guess()
)




# =========================================================
# START GAME
# =========================================================


draw_background()
animate_snow()
new_game()


root.mainloop()

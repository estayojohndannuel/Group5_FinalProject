import tkinter as tk
import random
import math
import ast
import operator


# =========================================================
   # Group_5 CHRISTMAS SCIENTIFIC CALCULATOR
# =========================================================


root = tk.Tk()
root.title("Group_5 | Christmas Scientific Calculator")
root.geometry("1350x950")
root.minsize(1050, 800)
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


# FIXED: Missing color definitions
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


   canvas.create_line(
       x, 0,
       x, y - radius,
       fill=GOLD,
       width=2,
       tags="background"
   )


   canvas.create_rectangle(
       x - 5,
       y - radius - 7,
       x + 5,
       y - radius,
       fill=GOLD,
       outline="#FFE5A0",
       tags="background"
   )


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


   # Pine garland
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


   # Pine branches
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


   # Christmas balls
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


   x = random.randint(0, 1350)
   y = random.randint(0, 950)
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
# CALCULATOR VARIABLES
# =========================================================


expression = tk.StringVar()
mode = tk.StringVar(value="DEG")


last_answer = 0


history = []
redo_history = []




# =========================================================
# UNDO AND REDO
# =========================================================


def save_history():


   current = expression.get()


   if not history or history[-1] != current:
       history.append(current)


   if len(history) > 100:
       history.pop(0)


   redo_history.clear()




def undo():


   if not history:


       result_label.config(
           text="Nothing to undo!"
       )


       return


   redo_history.append(expression.get())


   expression.set(history.pop())


   result_label.config(
       text="↶ Undo successful"
   )




def redo():


   if not redo_history:


       result_label.config(
           text="Nothing to redo!"
       )


       return


   history.append(expression.get())


   expression.set(redo_history.pop())


   result_label.config(
       text="↷ Redo successful"
   )




# =========================================================
# BUTTON FUNCTIONS
# =========================================================


def press(value):


   save_history()


   expression.set(
       expression.get() + value
   )




def insert_function(value):


   save_history()


   expression.set(
       expression.get() + value
   )




def clear():


   if expression.get():
       save_history()


   expression.set("")


   result_label.config(
       text="❄ Display cleared!"
   )




def delete():


   if expression.get():
       save_history()


   expression.set(
       expression.get()[:-1]
   )




def square():


   save_history()


   expression.set(
       expression.get() + "**2"
   )




def cube():


   save_history()


   expression.set(
       expression.get() + "**3"
   )




def power():


   save_history()


   expression.set(
       expression.get() + "**"
   )




def reciprocal():


   current = expression.get()


   if current:


       save_history()


       expression.set(
           "1/(" + current + ")"
       )


   else:


       press("1/(")




def change_sign():


   current = expression.get()


   if current:


       save_history()


       expression.set(
           "-(" + current + ")"
       )


   else:


       press("-")




def toggle_mode(new_mode):


   mode.set(new_mode)


   result_label.config(
       text="Angle mode: " + new_mode
   )




def insert_answer():


   press("Ans")




# =========================================================
# SCIENTIFIC CALCULATOR ENGINE
# =========================================================


binary_ops = {
   ast.Add: operator.add,
   ast.Sub: operator.sub,
   ast.Mult: operator.mul,
   ast.Div: operator.truediv,
   ast.Pow: operator.pow,
   ast.Mod: operator.mod
}


unary_ops = {
   ast.UAdd: operator.pos,
   ast.USub: operator.neg
}




def trig_sin(x):


   if mode.get() == "DEG":
       x = math.radians(x)


   return math.sin(x)




def trig_cos(x):


   if mode.get() == "DEG":
       x = math.radians(x)


   return math.cos(x)




def trig_tan(x):


   if mode.get() == "DEG":
       x = math.radians(x)


   return math.tan(x)




def inverse_angle(value):


   if mode.get() == "DEG":
       return math.degrees(value)


   return value




def sec(x):
   return 1 / trig_cos(x)




def csc(x):
   return 1 / trig_sin(x)




def cot(x):
   return 1 / trig_tan(x)




def cbrt(x):


   return math.copysign(
       abs(x) ** (1 / 3),
       x
   )




# =========================================================
# SAFE EXPRESSION EVALUATOR
# =========================================================


def evaluate_node(node):


   global last_answer


   if isinstance(node, ast.Expression):


       return evaluate_node(node.body)


   if isinstance(node, ast.Constant):


       if type(node.value) in (int, float):
           return node.value


   if isinstance(node, ast.BinOp):


       if type(node.op) in binary_ops:


           left = evaluate_node(node.left)
           right = evaluate_node(node.right)


           return binary_ops[type(node.op)](
               left,
               right
           )


   if isinstance(node, ast.UnaryOp):


       if type(node.op) in unary_ops:


           return unary_ops[type(node.op)](
               evaluate_node(node.operand)
           )


   if isinstance(node, ast.Name):


       constants = {
           "pi": math.pi,
           "e": math.e,
           "Ans": last_answer
       }


       if node.id in constants:
           return constants[node.id]


       raise ValueError("Unknown constant")


   if isinstance(node, ast.Call):


       if not isinstance(node.func, ast.Name):
           raise ValueError("Invalid function")


       functions = {


           "sin": trig_sin,
           "cos": trig_cos,
           "tan": trig_tan,


           "asin": lambda x: inverse_angle(
               math.asin(x)
           ),


           "acos": lambda x: inverse_angle(
               math.acos(x)
           ),


           "atan": lambda x: inverse_angle(
               math.atan(x)
           ),


           "sinh": math.sinh,
           "cosh": math.cosh,
           "tanh": math.tanh,


           "asinh": math.asinh,
           "acosh": math.acosh,
           "atanh": math.atanh,


           "sec": sec,
           "csc": csc,
           "cot": cot,


           "sqrt": math.sqrt,
           "cbrt": cbrt,
           "abs": abs,


           "log": math.log10,
           "ln": math.log,
           "exp": math.exp,


           "factorial": math.factorial,
           "floor": math.floor,
           "ceil": math.ceil
       }


       name = node.func.id


       if (
           name not in functions
           or len(node.args) != 1
           or node.keywords
       ):


           raise ValueError("Invalid function")


       return functions[name](
           evaluate_node(node.args[0])
       )


   raise ValueError("Invalid expression")




# =========================================================
# CALCULATE
# =========================================================


def calculate():


   global last_answer


   try:


       expr = expression.get().replace(
           "^", "**"
       )


       answer = evaluate_node(
           ast.parse(expr, mode="eval")
       )


       if isinstance(answer, complex):
           raise ValueError("Complex result")


       if not math.isfinite(answer):
           raise ValueError("Invalid result")


       save_history()


       last_answer = answer


       if isinstance(answer, float):


           if answer.is_integer():
               answer = int(answer)


           else:
               answer = round(answer, 12)


       expression.set(str(answer))


       result_label.config(
           text="🎁 Calculation successful!",
           fg=GOLD
       )


   except Exception:


       result_label.config(
           text="❌ Invalid expression or math error",
           fg="#FFD0D0"
       )




# =========================================================
# MAIN CALCULATOR PANEL
# =========================================================


panel = tk.Frame(
   root,
   bg=GREEN,
   padx=18,
   pady=10,
   highlightthickness=2,
   highlightbackground=GOLD
)


panel.place(
   relx=0.5,
   rely=0.565,
   relwidth=0.95,
   relheight=0.82,
   anchor="center"
)


panel.grid_columnconfigure(0, weight=1)
panel.grid_rowconfigure(3, weight=1)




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
   text="🎄 Group_5 🎄",
   font=("Georgia", 29, "bold"),
   bg=GREEN,
   fg=WHITE
).pack()


tk.Label(
   header,
   text="✦ CHRISTMAS SCIENTIFIC CALCULATOR ✦",
   font=("Georgia", 12, "bold"),
   bg=GREEN,
   fg=GOLD
).pack(pady=(0, 8))




# =========================================================
# DISPLAY
# =========================================================


display = tk.Entry(
   panel,
   textvariable=expression,
   font=("Consolas", 30, "bold"),
   bg=DISPLAY_BG,
   fg="#B8FFD0",
   insertbackground=WHITE,
   justify="right",
   relief="flat",
   bd=0
)


display.grid(
   row=1,
   column=0,
   sticky="ew",
   ipady=15,
   pady=8
)




result_label = tk.Label(
   panel,
   text="❄ Ready for calculations!",
   font=("Georgia", 11, "bold"),
   bg=GREEN,
   fg=WHITE
)


result_label.grid(
   row=2,
   column=0,
   sticky="e",
   pady=5
)




# =========================================================
# ORGANIZED SCIENTIFIC KEYPAD
# 8 COLUMNS x 7 ROWS
# =========================================================


button_frame = tk.Frame(
   panel,
   bg=GREEN
)


button_frame.grid(
   row=3,
   column=0,
   sticky="nsew",
   pady=8
)


for col in range(8):


   button_frame.grid_columnconfigure(
       col,
       weight=1,
       uniform="key"
   )


for row in range(7):


   button_frame.grid_rowconfigure(
       row,
       weight=1,
       uniform="key"
   )




# =========================================================
# BUTTON MATRIX
# =========================================================


buttons = [


   [
       ("sin", lambda: insert_function("sin("), "science"),
       ("cos", lambda: insert_function("cos("), "science"),
       ("tan", lambda: insert_function("tan("), "science"),
       ("asin", lambda: insert_function("asin("), "science"),
       ("acos", lambda: insert_function("acos("), "science"),
       ("atan", lambda: insert_function("atan("), "science"),
       ("sinh", lambda: insert_function("sinh("), "science"),
       ("AC", clear, "clear")
   ],


   [
       ("cosh", lambda: insert_function("cosh("), "science"),
       ("tanh", lambda: insert_function("tanh("), "science"),
       ("asinh", lambda: insert_function("asinh("), "science"),
       ("acosh", lambda: insert_function("acosh("), "science"),
       ("atanh", lambda: insert_function("atanh("), "science"),
       ("sec", lambda: insert_function("sec("), "science"),
       ("csc", lambda: insert_function("csc("), "science"),
       ("÷", lambda: press("/"), "operator")
   ],


   [
       ("cot", lambda: insert_function("cot("), "science"),
       ("sqrt", lambda: insert_function("sqrt("), "science"),
       ("cbrt", lambda: insert_function("cbrt("), "science"),
       ("abs", lambda: insert_function("abs("), "science"),
       ("log", lambda: insert_function("log("), "science"),
       ("ln", lambda: insert_function("ln("), "science"),
       ("exp", lambda: insert_function("exp("), "science"),
       ("×", lambda: press("*"), "operator")
   ],


   [
       ("7", lambda: press("7"), "number"),
       ("8", lambda: press("8"), "number"),
       ("9", lambda: press("9"), "number"),
       ("x²", square, "function"),
       ("x³", cube, "function"),
       ("xʸ", power, "function"),
       ("n!", lambda: insert_function("factorial("), "function"),
       ("−", lambda: press("-"), "operator")
   ],


   [
       ("4", lambda: press("4"), "number"),
       ("5", lambda: press("5"), "number"),
       ("6", lambda: press("6"), "number"),
       ("10^x", lambda: insert_function("10**("), "function"),
       ("e^x", lambda: insert_function("e**("), "function"),
       ("1/x", reciprocal, "function"),
       ("Ans", insert_answer, "constant"),
       ("+", lambda: press("+"), "operator")
   ],


   [
       ("1", lambda: press("1"), "number"),
       ("2", lambda: press("2"), "number"),
       ("3", lambda: press("3"), "number"),
       ("π", lambda: press("pi"), "constant"),
       ("e", lambda: press("e"), "constant"),
       ("(", lambda: press("("), "constant"),
       (")", lambda: press(")"), "constant"),
       ("=", calculate, "equal")
   ],


   [
       ("0", lambda: press("0"), "number"),
       (".", lambda: press("."), "number"),
       ("+/−", change_sign, "function"),
       ("DEL", delete, "clear"),
       ("DEG", lambda: toggle_mode("DEG"), "mode"),
       ("RAD", lambda: toggle_mode("RAD"), "mode"),
       ("mod", lambda: press("%"), "constant"),
       ("", None, "empty")
   ]
]




# =========================================================
# BUTTON COLORS
# =========================================================


button_colors = {
   "science": SCI_GREEN,
   "function": FUNCTION_GREEN,
   "constant": BUTTON_GREEN,
   "number": DARK_GREEN,
   "operator": RED,
   "clear": DARK_RED,
   "equal": GOLD,
   "mode": GOLD,
   "empty": GREEN
}




def make_key(parent, text, command, color):


   return tk.Button(
       parent,
       text=text,
       command=command,
       font=("Georgia", 12, "bold"),
       bg=color,
       fg=WHITE,
       activebackground="#D94B5C",
       activeforeground=WHITE,
       relief="flat",
       bd=0,
       cursor="hand2",
       wraplength=110
   )




# =========================================================
# CREATE BUTTONS
# =========================================================


for r, row in enumerate(buttons):


   for c, (label, command, category) in enumerate(row):


       if category == "empty":
           continue


       color = button_colors[category]


       button = make_key(
           button_frame,
           label,
           command,
           color
       )


       button.grid(
           row=r,
           column=c,
           sticky="nsew",
           padx=4,
           pady=4,
           ipadx=3,
           ipady=10
       )




# =========================================================
# BOTTOM CONTROLS
# =========================================================


controls = tk.Frame(
   panel,
   bg=GREEN
)


controls.grid(
   row=4,
   column=0,
   sticky="ew",
   pady=7
)


for col in range(3):


   controls.grid_columnconfigure(
       col,
       weight=1
   )




def control_button(text, command, color):


   return tk.Button(
       controls,
       text=text,
       command=command,
       font=("Georgia", 12, "bold"),
       bg=color,
       fg=WHITE,
       activebackground="#D94B5C",
       activeforeground=WHITE,
       relief="flat",
       bd=0,
       cursor="hand2",
       height=2
   )




control_button(
   "↶ UNDO",
   undo,
   "#254E3B"
).grid(
   row=0,
   column=0,
   sticky="ew",
   padx=5
)


control_button(
   "↷ REDO",
   redo,
   "#254E3B"
).grid(
   row=0,
   column=1,
   sticky="ew",
   padx=5
)


control_button(
   "🎄 CLEAR ALL",
   clear,
   RED
).grid(
   row=0,
   column=2,
   sticky="ew",
   padx=5
)




# =========================================================
# FOOTER
# =========================================================


tk.Label(
   panel,
   text="🎅 Merry Christmas & Happy Calculating! 🎄",
   font=("Georgia", 11, "italic"),
   bg=GREEN,
   fg=WHITE
).grid(
   row=5,
   column=0,
   pady=5
)




# =========================================================
# KEYBOARD SHORTCUTS
# =========================================================


root.bind(
   "<Return>",
   lambda event: calculate()
)


root.bind(
   "<Escape>",
   lambda event: clear()
)


root.bind(
   "<BackSpace>",
   lambda event: delete()
)




# =========================================================
# START APPLICATION
# =========================================================


draw_background()
animate_snow()


root.mainloop()
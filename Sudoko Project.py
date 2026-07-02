import tkinter as tk
from tkinter import messagebox
import copy

# ---------------- SUDOKU LOGIC ---------------- #

board = [
    [6,3,0,8,1,0,9,0,0],
    [0,8,0,0,0,0,0,7,0],
    [9,0,0,0,5,0,0,0,0],
    [0,0,4,1,0,0,7,0,8],
    [0,0,0,5,0,6,0,0,0],
    [3,0,6,0,0,8,1,0,0],
    [0,0,0,0,7,0,0,0,5],
    [0,7,0,0,0,0,0,4,0],
    [0,0,2,0,8,5,0,3,7]
]

def find_empty(b):
    for i in range(9):
        for j in range(9):
            if b[i][j] == 0:
                return i, j
    return None

def valid(b, num, pos):
    r, c = pos
    if num in b[r]:
        return False
    for i in range(9):
        if b[i][c] == num:
            return False
    br, bc = r//3*3, c//3*3
    for i in range(br, br+3):
        for j in range(bc, bc+3):
            if b[i][j] == num:
                return False
    return True

def solve(b):
    find = find_empty(b)
    if not find:
        return True
    r, c = find
    for n in range(1, 10):
        if valid(b, n, (r, c)):
            b[r][c] = n
            if solve(b):
                return True
            b[r][c] = 0
    return False

solution = copy.deepcopy(board)
solve(solution)

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Sudoku")
root.geometry("460x520")
root.resizable(False, False)

cells = {}

def check_input(event, r, c):
    val = cells[(r, c)].get()
    if val == "":
        return

    if not val.isdigit() or not (1 <= int(val) <= 9):
        cells[(r, c)].delete(0, tk.END)
        return

    if int(val) != solution[r][c]:
        messagebox.showerror("Wrong Move", "❌ This number is incorrect")
        cells[(r, c)].delete(0, tk.END)
    else:
        # Correct user input → Dark Blue
        cells[(r, c)].config(fg="#0b3c8c")

# --------- SQUARE GRID WITH COLORS --------- #

for i in range(9):
    for j in range(9):

        pad_x = 2
        pad_y = 2
        if j % 3 == 0:
            pad_x = (6, 2)
        if i % 3 == 0:
            pad_y = (6, 2)

        e = tk.Entry(
            root,
            width=2,
            font=("Arial", 20),
            justify="center",
            bd=2,
            relief="solid"
        )

        e.grid(row=i, column=j, padx=pad_x, pady=pad_y)

        if board[i][j] != 0:
            # Given numbers → BLACK
            e.insert(0, board[i][j])
            e.config(
                state="disabled",
                disabledforeground="black"
            )
        else:
            e.bind("<FocusOut>", lambda event, r=i, c=j: check_input(event, r, c))

        cells[(i, j)] = e

# ---------------- BUTTON FUNCTIONS ---------------- #

def hint():
    for i in range(9):
        for j in range(9):
            if cells[(i, j)].get() == "":
                cells[(i, j)].insert(0, solution[i][j])
                cells[(i, j)].config(fg="#0b3c8c")  # Dark Blue
                return

def erase():
    widget = root.focus_get()
    if isinstance(widget, tk.Entry):
        widget.delete(0, tk.END)

def solve_all():
    for i in range(9):
        for j in range(9):
            cells[(i, j)].config(state="normal")
            cells[(i, j)].delete(0, tk.END)
            cells[(i, j)].insert(0, solution[i][j])
            cells[(i, j)].config(
                fg="#0b3c8c",
                state="disabled"
            )

# ---------------- BUTTONS ---------------- #

tk.Button(root, text="Hint", width=12, command=hint)\
    .grid(row=10, column=0, columnspan=3, pady=20)

tk.Button(root, text="Erase", width=12, command=erase)\
    .grid(row=10, column=3, columnspan=3)

tk.Button(root, text="Solve", width=12, command=solve_all)\
    .grid(row=10, column=6, columnspan=3)

root.mainloop()

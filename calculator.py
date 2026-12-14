
import tkinter as tk
import math
root = tk.Tk()
root.title("My Calculator")
root.geometry("350x450")
# Calculator display
display = tk.Entry(root, font=("Arial", 24), justify="right")
display.pack(pady=20, padx=10, fill="x")
# Button functions
# Insert numbers and operators
def click_button(value):
    display.insert(tk.END, value)
# Clear display
def clear_display():
    display.delete(0, tk.END)
# Delete last character
def delete_last():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])
# Percentage
def percentage():
    try:
        number = float(display.get())
        result = number / 100

        display.delete(0, tk.END)
        display.insert(tk.END, str(result))

    except ValueError:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
#Square root
def square_root():
    try:
        number = float(display.get())
        result = math.sqrt(number)

        display.delete(0, tk.END)
        display.insert(tk.END, str(result))

    except ValueError:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
# Calculate result
def calculate():
    try:
        expression = display.get()
        result = eval(expression)

        display.delete(0, tk.END)
        display.insert(tk.END, str(result))
    except Exception:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
# All buttons
buttons = [
    "C", "%", "DEL", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "-",
    "1", "2", "3", "+",
    "√", "0", ".", "="
]
# Button frame
frame = tk.Frame(root)
frame.pack()
# Creating buttons row-wise
row = 0
col = 0
for btn in buttons:
    button = tk.Button(
        frame,
        text=btn,
        font=("Arial", 18),
        width=5,
        height=2,
        command=lambda x=btn: (
            clear_display() if x == "C" else
            delete_last() if x == "DEL" else
            percentage() if x == "%" else
            square_root() if x == "√" else
            calculate() if x == "=" else
            click_button(x)
        )
    )
    button.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col == 4:
        col = 0
        row += 1
root.mainloop()        
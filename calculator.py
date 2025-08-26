import tkinter as tk

# ----------------------------
# Calculator Functions
# ----------------------------

# Add input when button pressed
def press(key):
    global expression
    expression += str(key)
    equation.set(expression)

# Evaluate the expression
def equalpress():
    try:
        global expression
        total = str(eval(expression))   # Calculate result
        equation.set(total)             # Show result
        expression = total              # Store result for next calculation
    except:
        equation.set(" error ")
        expression = ""

# Clear the display
def clear():
    global expression
    expression = ""
    equation.set("")

# ----------------------------
# Main GUI Window
# ----------------------------
root = tk.Tk()
root.title("Calculator")
root.geometry("320x450")
root.configure(bg="lightblue")

expression = ""          # Holds the expression
equation = tk.StringVar()

# ----------------------------
# Entry box (display screen)
# ----------------------------
entry = tk.Entry(root, textvariable=equation, font=('Arial', 20), bd=10,
                 insertwidth=2, width=14, borderwidth=4, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=20)

# ----------------------------
# Buttons
# ----------------------------
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

for (text, row, col) in buttons:
    if text == "=":
        b = tk.Button(root, text=text, padx=20, pady=20, bg="lightgreen",
                      font=('Arial', 14), command=equalpress)
    else:
        b = tk.Button(root, text=text, padx=20, pady=20, bg="white",
                      font=('Arial', 14), command=lambda t=text: press(t))
    b.grid(row=row, column=col, sticky="nsew")

# Clear button (bottom full row)
clear_btn = tk.Button(root, text="C", padx=20, pady=20, bg="tomato",
                      font=('Arial', 14), command=clear)
clear_btn.grid(row=5, column=0, columnspan=4, sticky="nsew")

# ----------------------------
# Responsive Grid (resizable)
# ----------------------------
for i in range(6):
    root.rowconfigure(i, weight=1)
for j in range(4):
    root.columnconfigure(j, weight=1)

# ----------------------------
# Run the App
# ----------------------------
root.mainloop()

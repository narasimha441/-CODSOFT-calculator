import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operation_var.get()

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero")
                return
            result = num1 / num2
        else:
            messagebox.showerror("Error", "Invalid Operation")
            return

        result_label.config(text=f"Result: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create GUI window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("300x250")
window.resizable(False, False)

# Number entries
tk.Label(window, text="Enter first number:").pack(pady=5)
entry1 = tk.Entry(window)
entry1.pack()

tk.Label(window, text="Enter second number:").pack(pady=5)
entry2 = tk.Entry(window)
entry2.pack()

# Operation selection
tk.Label(window, text="Choose Operation:").pack(pady=5)
operation_var = tk.StringVar(value="+")
operations = ["+", "-", "*", "/"]
operation_menu = tk.OptionMenu(window, operation_var, *operations)
operation_menu.pack()

# Calculate button
tk.Button(window, text="Calculate", command=calculate).pack(pady=10)

# Result label
result_label = tk.Label(window, text="Result: ", font=("Arial", 12))
result_label.pack(pady=10)

# Run the GUI
window.mainloop()

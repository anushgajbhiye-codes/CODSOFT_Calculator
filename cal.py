import tkinter as tk
from tkinter import messagebox

# Function to perform calculation
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        op = operation.get()

        if op == "+":
            result.set(num1 + num2)
        elif op == "-":
            result.set(num1 - num2)
        elif op == "*":
            result.set(num1 * num2)
        elif op == "/":
            if num2 != 0:
                result.set(num1 / num2)
            else:
                messagebox.showerror("Error", "Division by zero not allowed!")
                result.set("")
        else:
            messagebox.showerror("Error", "Invalid Operation!")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

# Main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x300")
root.configure(bg="#f0f0f0")

# Input fields
tk.Label(root, text="Enter first number:", bg="#f0f0f0").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack(pady=5)

tk.Label(root, text="Enter second number:", bg="#f0f0f0").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack(pady=5)

# Operation selection
tk.Label(root, text="Select operation:", bg="#f0f0f0").pack(pady=5)
operation = tk.StringVar(value="+")
tk.OptionMenu(root, operation, "+", "-", "*", "/").pack(pady=5)

# Calculate button
tk.Button(root, text="Calculate", command=calculate, bg="#4CAF50", fg="white", width=15).pack(pady=10)

# Result display
result = tk.StringVar()
tk.Label(root, text="Result:", bg="#f0f0f0").pack(pady=5)
tk.Entry(root, textvariable=result, state="readonly").pack(pady=5)

# Run the GUI loop
root.mainloop()

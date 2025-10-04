import tkinter as tk
from tkinter import ttk, messagebox
 
def calculate_bmi():
    try:
        weight = float(weight_var.get())
        height_cm = float(height_var.get())
        if weight <= 0 or height_cm <= 0:
            raise ValueError
 
        height_m = height_cm / 100.0  # convert cm -> meters
        bmi = weight / (height_m ** 2)
        bmi_rounded = round(bmi, 2)
        category = bmi_category(bmi)
 
        bmi_value_label.config(text=f"{bmi_rounded}")
        category_value_label.config(text=category)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter positive numbers for weight and height.")
 
def bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"
 
def clear_fields():
    weight_var.set("")
    height_var.set("")
    bmi_value_label.config(text="—")
    category_value_label.config(text="—")
 
# --- UI setup ---
root = tk.Tk()
root.title("BMI Calculator")
root.resizable(False, False)
 
main = ttk.Frame(root, padding=16)
main.grid()
 
# Title
ttk.Label(main, text="BMI Calculator", font=("Segoe UI", 16, "bold")).grid(column=0, row=0, columnspan=2, pady=(0, 10))
 
# Inputs
weight_var = tk.StringVar()
height_var = tk.StringVar()
 
ttk.Label(main, text="Weight (kg):").grid(column=0, row=1, sticky="e", padx=(0, 8), pady=4)
ttk.Entry(main, textvariable=weight_var, width=20).grid(column=1, row=1, sticky="w", pady=4)
 
ttk.Label(main, text="Height (cm):").grid(column=0, row=2, sticky="e", padx=(0, 8), pady=4)
ttk.Entry(main, textvariable=height_var, width=20).grid(column=1, row=2, sticky="w", pady=4)
 
# Buttons
btn_row = ttk.Frame(main)
btn_row.grid(column=0, row=3, columnspan=2, pady=10)
ttk.Button(btn_row, text="Calculate", command=calculate_bmi).grid(column=0, row=0, padx=5)
ttk.Button(btn_row, text="Clear", command=clear_fields).grid(column=1, row=0, padx=5)
 
# Results
ttk.Label(main, text="BMI:").grid(column=0, row=4, sticky="e", padx=(0, 8), pady=4)
bmi_value_label = ttk.Label(main, text="—", font=("Segoe UI", 12, "bold"))
bmi_value_label.grid(column=1, row=4, sticky="w", pady=4)
 
ttk.Label(main, text="Category:").grid(column=0, row=5, sticky="e", padx=(0, 8), pady=4)
category_value_label = ttk.Label(main, text="—", font=("Segoe UI", 12, "bold"))
category_value_label.grid(column=1, row=5, sticky="w", pady=4)
 
# Little tip
ttk.Label(
    main,
    text="Tip: Height is in centimeters (e.g., 170).",
    foreground="#666"
).grid(column=0, row=6, columnspan=2, pady=(8, 0))
 
root.mainloop()
 
 
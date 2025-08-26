import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        P = float(entry_principal.get())
        R = float(entry_rate.get())
        T = float(entry_time.get())
        

        SI = (P * R * T) / 100
        

        CI = P * ((1 + R / 100) ** T) - P
        
        result_label.config(
            text=f"Simple Interest: {SI:.2f}\nCompound Interest: {CI:.2f}"
        )
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers")

root = tk.Tk()
root.title("Interest Calculator")
root.geometry("400x300")

tk.Label(root, text="Simple & Compound Interest Calculator", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Principal Amount:").pack(pady=5)
entry_principal = tk.Entry(root)
entry_principal.pack(pady=5)

tk.Label(root, text="Time Period (in years):").pack(pady=5)
entry_time = tk.Entry(root)
entry_time.pack(pady=5)

tk.Label(root, text="Rate of Interest (%):").pack(pady=5)
entry_rate = tk.Entry(root)
entry_rate.pack(pady=5)

tk.Button(root, text="Calculate", command=calculate_interest).pack(pady=15)

result_label = tk.Label(root, text="Simple Interest: \nCompound Interest: ", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()

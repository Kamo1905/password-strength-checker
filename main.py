import tkinter as tk 
import re

def check_strength():
    password = entry.get()

    strength = 0

    # Rules 
    if len(password) >= 8:
        strength += 1
    if re.search("[a-z]", password) and re.search("[A-Z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Result
    if strength <= 1:
        result_label.config(text="Weak", fg="red")
    elif strength == 2 or strength == 3:
        result_label.config(text="Medium", fg="orange")
    else:
        result_label.config(text="Strong", fg="green")

    suggestions = []
    
    if len(password) < 8:
        suggestions.append("Use at least 8 characters.")
    if not re.search("[A-Z]", password):
        suggestions.append("Include uppercase letters.")
    if not re.search("[0-9]", password):
        suggestions.append("Include numbers.")
    if not re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        suggestions.append("Include special characters.")

    suggestion_label.config(text="\n".join(suggestions))

def toggle_password():
    if entry.cget('show') == '*':
        entry.config(show='')
    else:
        entry.config(show='*')

# GUI
root = tk.Tk()
root.title("Kamo's Password Strength Checker")

tk.Label(root, text="Enter Password").pack()
suggestion_label = tk.Label(root, text="", fg="blue")
suggestion_label.pack()

entry = tk.Entry(root, show="*")
entry.pack()

tk.Button(root, text= "Check Strength", command=check_strength).pack()
tk.Button(root, text="Show/Hide Password", command=toggle_password).pack()

result_label = tk.Label(root, text="")
result_label.pack()
root.mainloop()
import tkinter as tk
import random
import string


#Main Window 
root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("600x400")
root.config(bg="#f0f5f7")

#Container
main_frame = tk.Frame(root, bg="#f0f5f7")
main_frame.pack(fill="both", expand=True)

# Configure grid for centering
main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_columnconfigure(1, weight=1)
main_frame.grid_columnconfigure(2, weight=1)

# Steps
steps = [
    "Welcome to the Secure Password Generator! Let's create a strong password together.",
    "Step 1: Use at least 12 characters. Longer passwords are more secure.",
    "Step 2: Include a mix of uppercase letters, lowercase letters, numbers, and special characters.",
    "Step 3: Add Numbers: Incorporate digits to increase complexity.",
    "Step 4: Include Special Characters: Use symbols like !, @, #, $, etc. to enhance security.",
    "Step 5: Avoid Using Personal Information: Don't use easily guessable information like your name, birthdate, or common words.",
    "Step 6: Do not resuse passwords across multiple accounts. Each account should have a unique password.",
    "Final Step: Test Your Password: Use online tools to check the strength of your password and ensure it's not easily guessable."

]

current_step = 0  

#Label (descriptive widget)
step_label = tk.Label(main_frame, text=steps[current_step], wraplength=500, bg="#f0f5f7", font=("Arial", 10))
step_label.grid(row=0, column=0, columnspan=3, pady=20, sticky="ew", padx=20)

#Entry box 
password_entry = tk.Entry(main_frame, width=40)
password_entry.grid(row=1, column=1, pady=10)

# Feedback label
feedback_label = tk.Label(main_frame, text="", bg="#f0f5f7")
feedback_label.grid(row=2, column=1, pady=10)

#Functions
def next_step():    
    global current_step
    if current_step < len(steps) - 1:
        current_step += 1
        step_label.config(text=steps[current_step])

def previous_step():
    global current_step
    if current_step > 0:
        current_step -= 1
        step_label.config(text=steps[current_step])

def check_password():
    password = password_entry.get()
    score = 0 

    if len(password) >= 12:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    

    if score <= 2:
        feedback_label.config(text="Weak Password", fg="red")
    elif score == 3 or score == 4:
        feedback_label.config(text="Moderate Password", fg="orange")
    else:
        feedback_label.config(text="Strong Password", fg="green")

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*()"
    password = ''.join(random.choice(chars) for _ in range(12))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def toggle_password():
    if password_entry.cget('show') == '':
        password_entry.config(show='*')
    else:
        password_entry.config(show='')

def reset():
    password_entry.delete(0, tk.END)
    feedback_label.config(text="")

#Buttons
tk.Button(main_frame, text="Previous", command=previous_step, bg="#d4e6f1", activebackground="#aed6f1").grid(row=3, column=0, padx=5, pady=10, sticky="ew")
tk.Button(main_frame, text="Next", command=next_step, bg="#d4e6f1", activebackground="#aed6f1").grid(row=3, column=2, padx=5, pady=10, sticky="ew")
tk.Button(main_frame, text="Check Password", command=check_password, bg="#d4e6f1", activebackground="#aed6f1").grid(row=4, column=0, padx=5, pady=10, sticky="ew")
tk.Button(main_frame, text="Generate Password", command=generate_password, bg="#d4e6f1", activebackground="#aed6f1").grid(row=4, column=1, padx=5, pady=10, sticky="ew")
tk.Button(main_frame, text="Toggle Password", command=toggle_password, bg="#d4e6f1", activebackground="#aed6f1").grid(row=4, column=2, padx=5, pady=10, sticky="ew")
tk.Button(main_frame, text="Reset", command=reset, bg="#d4e6f1", activebackground="#aed6f1").grid(row=5, column=1, padx=5, pady=10, sticky="ew")

root.mainloop()



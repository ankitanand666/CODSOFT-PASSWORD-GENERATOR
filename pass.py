import tkinter as tk
from tkinter import messagebox
import random
import string

class PasswordGeneratorApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Password Generator")
        self.master.geometry("400x350")
        self.master.configure(bg="#f4f7f6")

        tk.Label(master, text="Password Generator", font=("Arial", 18, "bold"),
                 bg="#f4f7f6", fg="#2c3e50").pack(pady=15)

        tk.Label(master, text="Password Length:", font=("Arial", 10), bg="#f4f7f6").pack()
        self.length_input = tk.Entry(master, font=("Arial", 12), justify='center', width=10)
        self.length_input.insert(0, "12")
        self.length_input.pack(pady=5)

        self.password_var = tk.StringVar()
        self.password_entry = tk.Entry(master, textvariable=self.password_var, font=("Arial", 14),
                                       bg="#ecf0f1", justify='center', width=25)
        self.password_entry.pack(pady=15)

        button_frame = tk.Frame(master, bg="#f4f7f6")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Generate", font=("Arial", 11, "bold"),
                  bg="#27ae60", fg="white", padx=15, pady=5,
                  command=self.generate_password).pack(side=tk.LEFT, padx=5)

        tk.Button(button_frame, text="Copy", font=("Arial", 11, "bold"),
                  bg="#2980b9", fg="white", padx=25, pady=5,
                  command=self.copy_password).pack(side=tk.LEFT, padx=5)

        self.status_label = tk.Label(master, text="", font=("Arial", 9, "italic"),
                                     bg="#f4f7f6", fg="#7f8c8d")
        self.status_label.pack(pady=10)

    def generate_password(self):
        try:
            length = int(self.length_input.get())
            if length < 1:
                messagebox.showwarning("Warning", "Password length must be at least 1.")
                return

            all_chars = string.ascii_letters + string.digits + string.punctuation
            password = ''.join(random.choice(all_chars) for _ in range(length))
            self.password_var.set(password)
            self.status_label.config(text="New password generated!", fg="#7f8c8d")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")

    def copy_password(self):
        password = self.password_var.get()
        if password:
            self.master.clipboard_clear()
            self.master.clipboard_append(password)
            self.status_label.config(text="Copied to clipboard!", fg="#27ae60")
        else:
            self.status_label.config(text="No password to copy.", fg="#c0392b")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()

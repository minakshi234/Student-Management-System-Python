import tkinter as tk
from tkinter import messagebox

class LoginWindow:

    def __init__(self, root, success_callback):
        self.root = root
        self.success_callback = success_callback

        self.root.title("Login")
        self.root.geometry("500x400")
        self.root.configure(bg="#1e293b")

        tk.Label(
            root,
            text="Student Management System",
            font=("Arial", 18, "bold"),
            bg="#1e293b",
            fg="white"
        ).pack(pady=20)

        tk.Label(
            root,
            text="Username",
            bg="#1e293b",
            fg="white"
        ).pack()

        self.username = tk.Entry(root, width=30)
        self.username.pack(pady=5)

        tk.Label(
            root,
            text="Password",
            bg="#1e293b",
            fg="white"
        ).pack()

        self.password = tk.Entry(root, show="*", width=30)
        self.password.pack(pady=5)

        # LOGIN BUTTON
        self.login_btn = tk.Button(
            root,
            text="LOGIN",
            bg="blue",
            fg="white",
            width=20,
            height=2,
            command=self.login
        )
        self.login_btn.pack(pady=20)

    def login(self):

        username = self.username.get()
        password = self.password.get()

        if username == "admin" and password == "admin123":
            self.root.destroy()
            self.success_callback()
        else:
            messagebox.showerror(
                "Error",
                "Invalid Username or Password"
            )
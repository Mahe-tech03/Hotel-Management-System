import tkinter as tk
from tkinter import messagebox
import sqlite3
from utils import set_background  

def connect_db():
    return sqlite3.connect("hotel.db")

def login_screen(on_success):
    root = tk.Tk()
    root.title("Hotel Management Login")
    root.geometry("400x300")

    # Set Background
    set_background(root, "images/bg_login_dashboard.jpg", 400, 300)

    # Widgets
    tk.Label(root, text="Login", font=("Arial", 20, "bold"), bg="white").pack(pady=20)

    tk.Label(root, text="Username:", bg="white").pack()
    username_entry = tk.Entry(root, width=30)
    username_entry.pack(pady=5)

    tk.Label(root, text="Password:", bg="white").pack()
    password_entry = tk.Entry(root, show="*", width=30)
    password_entry.pack(pady=5)

    def handle_login():
        username = username_entry.get()
        password = password_entry.get()

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        result = cursor.fetchone()
        conn.close()

        if result:
            root.destroy()
            on_success()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    tk.Button(root, text="Login", command=handle_login, bg="#3498db", fg="white", width=15).pack(pady=20)

    root.mainloop()

# Test standalone
if __name__ == "__main__":
    login_screen(on_success=lambda: print("Login successful!"))

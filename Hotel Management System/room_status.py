import tkinter as tk
from tkinter import ttk
from db_manager import connect_db
from utils import set_background  

def show_room_status():
    window = tk.Toplevel()
    window.title("Room Availability")
    window.geometry("400x300")

    # Set Background 
    set_background(window, "images/bg_checkin_status.jpg", 400, 300)

    #  Treeview
    tree = ttk.Treeview(window, columns=("Room", "Status"), show="headings")
    tree.heading("Room", text="Room No")
    tree.heading("Status", text="Status")
    tree.pack(fill=tk.BOTH, expand=True)

    # Fetch Data
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT room_number, status FROM rooms")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", tk.END, values=row)

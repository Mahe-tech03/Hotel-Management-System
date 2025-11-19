import tkinter as tk
from tkinter import ttk
from db_manager import connect_db
from utils import set_background  

def open_view_bookings():
    window = tk.Toplevel()
    window.title("View Bookings")
    window.geometry("700x400")

    #  Set Background 
    set_background(window, "images/bg_booking_view.jpg", 700, 400)

    #  Title
    tk.Label(window, text="All Guest Bookings", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

    #  Treeview 
    columns = ("ID", "Guest", "Phone", "Room", "Check-in", "Check-out", "Status")
    tree = ttk.Treeview(window, columns=columns, show="headings", height=15)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=100)

    tree.pack(padx=10, pady=10)

    #  Fetch Data 
    conn = connect_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM bookings WHERE status IN ('Booked', 'Checked-In')")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", tk.END, values=row)

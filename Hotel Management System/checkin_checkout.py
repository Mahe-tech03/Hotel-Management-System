import tkinter as tk
from tkinter import messagebox
from db_manager import connect_db
from utils import set_background  

def open_checkin_checkout():
    window = tk.Toplevel()
    window.title("Check-In / Check-Out")
    window.geometry("400x300")

    # Set Background
    set_background(window, "images/bg_checkin_status.jpg", 400, 300)

    # Title
    tk.Label(window, text="Check-In / Check-Out", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

    tk.Label(window, text="Enter Room Number:", bg="white").pack()
    room_entry = tk.Entry(window)
    room_entry.pack(pady=5)

    def perform_checkin():
        room = room_entry.get().strip()
        if not room:
            messagebox.showerror("Error", "Please enter a room number.")
            return

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM bookings WHERE room_number=? AND status='Booked'", (room,))
        result = cursor.fetchone()

        if result:
            cursor.execute("UPDATE bookings SET status='Checked-In' WHERE id=?", (result[0],))
            cursor.execute("UPDATE rooms SET status='Occupied' WHERE room_number=?", (room,))
            conn.commit()
            messagebox.showinfo("Success", f"Guest in Room {room} has Checked-In.")
        else:
            messagebox.showerror("Error", f"No booked guest found for Room {room}.")
        conn.close()

    def perform_checkout():
        room = room_entry.get().strip()
        if not room:
            messagebox.showerror("Error", "Please enter a room number.")
            return

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM bookings WHERE room_number=? AND status='Checked-In'", (room,))
        result = cursor.fetchone()

        if result:
            cursor.execute("UPDATE bookings SET status='Checked-Out' WHERE id=?", (result[0],))
            cursor.execute("UPDATE rooms SET status='Available' WHERE room_number=?", (room,))
            conn.commit()
            messagebox.showinfo("Success", f"Guest in Room {room} has Checked-Out.")
        else:
            messagebox.showerror("Error", f"No checked-in guest found for Room {room}.")
        conn.close()

    tk.Button(window, text="Check-In", command=perform_checkin, bg="#27ae60", fg="white", width=15).pack(pady=10)
    tk.Button(window, text="Check-Out", command=perform_checkout, bg="#c0392b", fg="white", width=15).pack(pady=10)

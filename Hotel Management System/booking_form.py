import tkinter as tk
from tkinter import messagebox
from db_manager import connect_db
from utils import set_background  

def open_booking_form():
    def book_room():
        name = entry_name.get()
        phone = entry_phone.get()
        room = selected_room.get()

        if not name or not phone or room == "Select Room":
            messagebox.showwarning("Input Error", "All fields are required!")
            return

        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO bookings (name, phone, room_number, status) VALUES (?, ?, ?, ?)",
                (name, phone, room, "Booked")
            )
            cursor.execute("UPDATE rooms SET status = 'Booked' WHERE room_number = ?", (room,))
            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"Room {room} booked successfully!")
            win.destroy()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    win = tk.Toplevel()
    win.title("Book a Room")
    win.geometry("350x300")

    # Set Background
    set_background(win, "images/bg_booking_view.jpg", 350, 300)

    # Widgets
    tk.Label(win, text="Guest Name:", font=("Arial", 12), bg="white").pack(pady=5)
    entry_name = tk.Entry(win, width=30)
    entry_name.pack()

    tk.Label(win, text="Phone Number:", font=("Arial", 12), bg="white").pack(pady=5)
    entry_phone = tk.Entry(win, width=30)
    entry_phone.pack()

    tk.Label(win, text="Select Room:", font=("Arial", 12), bg="white").pack(pady=5)
    # Fetch available rooms from database
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT room_number FROM rooms WHERE status='Available'")
    rooms = [str(row[0]) for row in cursor.fetchall()]
    conn.close()

    selected_room = tk.StringVar(win)
    selected_room.set("Select Room")
    tk.OptionMenu(win, selected_room, *rooms).pack()

    tk.Button(win, text="Book Now", bg="#27ae60", fg="white", width=20, command=book_room).pack(pady=15)

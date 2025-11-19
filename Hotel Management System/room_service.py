            
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3
import os

def open_room_service():
    # Database setup
    conn = sqlite3.connect("hotel.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS room_service (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        booking_id INTEGER,
        service_item TEXT,
        quantity INTEGER
    )
    """)
    conn.commit()
    conn.close()

    # Function to add service
    def add_service():
        booking_id = entry_booking_id.get()
        item = service_var.get()
        qty = entry_qty.get()

        if booking_id and item and qty:
            conn = sqlite3.connect("hotel.db")
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO room_service (booking_id, service_item, quantity) VALUES (?, ?, ?)",
                (booking_id, item, qty)
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Room service added!")
            entry_booking_id.delete(0, tk.END)
            entry_qty.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please fill all fields")

    # GUI Setup
    root = tk.Toplevel()
    root.title("Room Service")
    root.geometry("800x500")

    # Background Image
    
    image_path = os.path.join(os.path.dirname(__file__), "images", "bg_room_service.jpg")

    if not os.path.exists(image_path):
        messagebox.showerror("Error", f"Background image not found:\n{image_path}")
        return

    bg_image = Image.open(image_path)
    bg_image = bg_image.resize((800, 500))
    bg_photo = ImageTk.PhotoImage(bg_image)

    
    bg_label = tk.Label(root, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    
    title_label = tk.Label(root, text="Room Service", font=("Arial", 24, "bold"), bg="white")
    title_label.place(x=300, y=30)

    tk.Label(root, text="Booking ID:", bg="white").place(x=200, y=100)
    entry_booking_id = tk.Entry(root)
    entry_booking_id.place(x=350, y=100)

    tk.Label(root, text="Service Item:", bg="white").place(x=200, y=150)
    service_var = tk.StringVar()
    service_options = ["Food", "Drinks", "Laundry"]
    service_menu = tk.OptionMenu(root, service_var, *service_options)
    service_menu.place(x=350, y=145)

    tk.Label(root, text="Quantity:", bg="white").place(x=200, y=200)
    entry_qty = tk.Entry(root)
    entry_qty.place(x=350, y=200)

    add_btn = tk.Button(root, text="Add Service", command=add_service, bg="#007bff", fg="white", width=15)
    add_btn.place(x=320, y=250)

    root.mainloop()

    

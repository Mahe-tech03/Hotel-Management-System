import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  
import sqlite3

def add_service():
    booking_id = entry_booking_id.get()
    item = service_var.get()
    qty = entry_qty.get()

    if booking_id and item and qty:
        conn = sqlite3.connect("hotel.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO room_service (booking_id, service_item, quantity) VALUES (?, ?, ?)",
                       (booking_id, item, qty))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Room service added!")
        entry_booking_id.delete(0, tk.END)
        entry_qty.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "Please fill all fields")

root = tk.Tk()
root.title("Room Service")
root.geometry("400x300")

#  Background Image
bg_image = Image.open("hotel_bg.jpg")  
bg_image = bg_image.resize((400, 300))  
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

#  GUI Elements 
tk.Label(root, text="Booking ID:", bg="white").place(x=50, y=50)
entry_booking_id = tk.Entry(root)
entry_booking_id.place(x=180, y=50)

tk.Label(root, text="Service Item:", bg="white").place(x=50, y=90)
service_var = tk.StringVar()
service_options = ["Food", "Drinks", "Laundry"]
service_menu = tk.OptionMenu(root, service_var, *service_options)
service_menu.place(x=180, y=85)

tk.Label(root, text="Quantity:", bg="white").place(x=50, y=130)
entry_qty = tk.Entry(root)
entry_qty.place(x=180, y=130)

tk.Button(root, text="Add Service", command=add_service).place(x=150, y=180)

root.mainloop()

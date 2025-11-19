import tkinter as tk
from booking_form import open_booking_form
from view_bookings import open_view_bookings
from checkin_checkout import open_checkin_checkout
from room_status import show_room_status
from room_service import open_room_service
from utils import set_background  

def open_dashboard():
    root = tk.Tk()
    root.title("Hotel Management - Dashboard")
    root.geometry("400x550")

    
    set_background(root, "images/bg_login_dashboard.jpg", 400, 550)

    # Title 
    tk.Label(root, text="Hotel Dashboard", font=("Arial", 24, "bold"), bg="white").pack(pady=30)

    # Buttons
    tk.Button(root, text="1. Book a Room", width=25, height=2, command=open_booking_form, bg="#27ae60", fg="white").pack(pady=10)
    tk.Button(root, text="2. View Bookings", width=25, height=2, command=open_view_bookings, bg="#2980b9", fg="white").pack(pady=10)
    tk.Button(root, text="3. Check-In / Check-Out", width=25, height=2, command=open_checkin_checkout, bg="#e67e22", fg="white").pack(pady=10)
    tk.Button(root, text="4. Room Availability", width=25, height=2, command=show_room_status, bg="#8e44ad", fg="white").pack(pady=10)
    tk.Button(root, text="5. Room Service", width=25, height=2, command=open_room_service, bg="#16a085", fg="white").pack(pady=10)
    tk.Button(root, text="6. Exit", width=25, height=2, command=root.destroy, bg="#c0392b", fg="white").pack(pady=10)

    root.mainloop()

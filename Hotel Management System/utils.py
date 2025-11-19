
from PIL import Image, ImageTk
import os
import tkinter as tk

def set_background(window, image_path, width, height):
    
    abs_path = os.path.join(os.path.dirname(__file__), image_path)
    
    if not os.path.exists(abs_path):
        print(f"⚠️ Image not found: {abs_path}")
        return  

    bg_image = Image.open(abs_path)
    bg_image = bg_image.resize((width, height))
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(window, image=bg_photo)
    bg_label.image = bg_photo   
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
                   

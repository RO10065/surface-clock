import tkinter as tk
from datetime import datetime

root = tk.Tk()
root.title("Surface Digital Clock")
root.configure(bg="black")
root.attributes("-fullscreen", True)

clock = tk.Label(root, font=("DejaVu Sans", 110, "bold"), bg="black", fg="#990000")
clock.pack(expand=True)

def update_clock():
    now = datetime.now()
    clock.config(text=now.strftime("%I:%M %p").lstrip("0"))
    root.after(1000, update_clock)

root.bind("<Escape>", lambda event: root.destroy())
update_clock()
root.mainloop()

import tkinter as tk
from tkinter import font as tkfont
from datetime import datetime

root = tk.Tk()
root.title("Surface Digital Clock")
root.configure(bg="black")
root.attributes("-fullscreen", True)
root.config(cursor="none")

clock_font = tkfont.Font(family="DejaVu Sans", size=100, weight="bold")
clock = tk.Label(root, font=clock_font, bg="black", fg="#FF9900", bd=0, highlightthickness=0)
clock.pack(expand=True, fill="both")

last_text = None
last_size = None

def update_clock():
    global last_text, last_size
    text = datetime.now().strftime("%I:%M %p").lstrip("0")
    width = root.winfo_width()
    height = root.winfo_height()
    if width < 100 or height < 100:
        width, height = root.winfo_screenwidth(), root.winfo_screenheight()
    if text != last_text or (width, height) != last_size:
        target_width = width * 0.95
        target_height = height * 0.80
        lo, hi = 1, 600
        while lo < hi:
            mid = (lo + hi + 1) // 2
            clock_font.configure(size=mid)
            if clock_font.measure(text) <= target_width and clock_font.metrics("linespace") <= target_height:
                lo = mid
            else:
                hi = mid - 1
        clock_font.configure(size=lo)
        clock.config(text=text)
        last_text, last_size = text, (width, height)
    root.after(1000, update_clock)

root.bind("<Escape>", lambda event: root.destroy())
root.after(100, update_clock)
root.mainloop()

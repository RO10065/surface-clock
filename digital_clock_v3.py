"""Surface clock v3: fullscreen amber time and date.

Standalone preview only. This does not lock the desktop or integrate with
XScreenSaver; do not use it as a security screensaver.
"""
import tkinter as tk
from tkinter import font as tkfont
from datetime import datetime

TIME_COLOR = '#FF9900'
DATE_COLOR = '#996000'
BACKGROUND = '#000000'

root = tk.Tk()
root.title('Surface Digital Clock v3')
root.configure(bg=BACKGROUND)
root.attributes('-fullscreen', True)
root.configure(cursor='none')

frame = tk.Frame(root, bg=BACKGROUND, bd=0, highlightthickness=0)
frame.pack(fill='both', expand=True)

time_font = tkfont.Font(family='DejaVu Sans', size=100, weight='bold')
date_font = tkfont.Font(family='DejaVu Sans', size=25)
time_label = tk.Label(frame, font=time_font, fg=TIME_COLOR, bg=BACKGROUND,
                      bd=0, highlightthickness=0)
date_label = tk.Label(frame, font=date_font, fg=DATE_COLOR, bg=BACKGROUND,
                      bd=0, highlightthickness=0)
time_label.pack(side='top', pady=(0, 0))
date_label.pack(side='top', pady=(0, 0))

last_layout = None

def fit_fonts(time_text, date_text, width, height):
    """Find largest time font fitting width, with date below it."""
    lo, hi = 1, 600
    while lo < hi:
        mid = (lo + hi + 1) // 2
        time_font.configure(size=mid)
        date_font.configure(size=max(1, round(mid * 0.25)))
        total_height = time_font.metrics('linespace') + date_font.metrics('linespace')
        if (time_font.measure(time_text) <= width * 0.95
                and date_font.measure(date_text) <= width * 0.90
                and total_height <= height * 0.85):
            lo = mid
        else:
            hi = mid - 1
    time_font.configure(size=lo)
    date_font.configure(size=max(1, round(lo * 0.25)))


def refresh():
    global last_layout
    now = datetime.now()
    time_text = now.strftime('%I:%M %p').lstrip('0')
    date_text = now.strftime('%A, %B ') + str(now.day)
    width, height = root.winfo_width(), root.winfo_height()
    if width < 100 or height < 100:
        width, height = root.winfo_screenwidth(), root.winfo_screenheight()
    state = (time_text, date_text, width, height)
    if state != last_layout:
        fit_fonts(time_text, date_text, width, height)
        time_label.configure(text=time_text)
        date_label.configure(text=date_text)
        last_layout = state
    root.after(1000, refresh)

# Preview-only exit; XScreenSaver integration will be handled separately.
root.bind('<Escape>', lambda event: root.destroy())
root.after(100, refresh)
root.mainloop()

"""Surface clock v6: supports XScreenSaver-owned windows via XSCREENSAVER_WINDOW.
XScreenSaver, not this script, must handle authentication.
"""
import tkinter as tk
from tkinter import font as tkfont
from datetime import datetime
import os
import re
import subprocess

# XScreenSaver sets this to the X11 window it owns. Tk embeds in that
# window instead of creating an independent fullscreen desktop window.
window_id = os.environ.get('XSCREENSAVER_WINDOW')
if window_id:
    root = tk.Tk(use=str(int(window_id, 0)))
else:
    root = tk.Tk()
root.title('Surface Digital Clock v6')
if window_id:
    # Embedded Tk defaults to a small window; explicitly match its X11 host.
    try:
        info = subprocess.run(['xwininfo', '-id', window_id],
                              capture_output=True, text=True, check=True, timeout=3).stdout
        w = int(re.search(r'^\s*Width:\s*(\d+)', info, re.M).group(1))
        h = int(re.search(r'^\s*Height:\s*(\d+)', info, re.M).group(1))
        root.geometry(f'{w}x{h}+0+0')
    except (OSError, ValueError, AttributeError, subprocess.SubprocessError):
        pass
root.configure(bg='#000000', cursor='none')
if not window_id:
    root.attributes('-fullscreen', True)

time_font = tkfont.Font(family='DejaVu Sans', size=100, weight='bold')
date_font = tkfont.Font(family='DejaVu Sans', size=40, weight='normal')
time_label = tk.Label(root, font=time_font, fg='#FF9900', bg='black', bd=0, highlightthickness=0)
date_label = tk.Label(root, font=date_font, fg='#996000', bg='black', bd=0, highlightthickness=0)

# Reserve enough width for the longest English day/month combination.
WEEKDAYS = ['Wednesday', 'Thursday', 'Saturday', 'Tuesday', 'Sunday', 'Monday', 'Friday']
MONTHS = ['September', 'November', 'December', 'February', 'January', 'October',
          'August', 'March', 'April', 'June', 'July', 'May']
DATE_CANDIDATES = [f'{day}, {month} 30' for day in WEEKDAYS for month in MONTHS]
DATE_CANDIDATES += [f'{day}, {month} 31' for day in WEEKDAYS for month in MONTHS]

last_state = None

def layout(time_text, date_text, width, height):
    # Time is centered at exactly half the display height, not the combined block.
    lo, hi = 1, 600
    while lo < hi:
        mid = (lo + hi + 1) // 2
        time_font.configure(size=mid)
        if (time_font.measure('12:59 PM') <= width * 0.95
                and time_font.metrics('linespace') <= height * 0.58):
            lo = mid
        else:
            hi = mid - 1
    time_font.configure(size=lo)

    # Larger, lighter date, sized against the longest possible label.
    desired = max(1, round(lo * 0.40))
    available_below = max(1, int(height * 0.48 - time_font.metrics('linespace') / 2 - 8))
    dlo, dhi = 1, desired
    while dlo < dhi:
        mid = (dlo + dhi + 1) // 2
        date_font.configure(size=mid)
        if (max(date_font.measure(s) for s in DATE_CANDIDATES) <= width * 0.94
                and date_font.metrics('linespace') <= available_below):
            dlo = mid
        else:
            dhi = mid - 1
    date_font.configure(size=dlo)

    time_label.configure(text=time_text)
    date_label.configure(text=date_text)
    time_label.place(relx=0.5, rely=0.5, anchor='center')
    date_y = height / 2 + time_font.metrics('linespace') / 2 + 8
    date_label.place(x=width / 2, y=date_y, anchor='n')


def update():
    global last_state
    now = datetime.now()
    time_text = now.strftime('%I:%M %p').lstrip('0')
    date_text = now.strftime('%A, %B ') + str(now.day)
    width, height = root.winfo_width(), root.winfo_height()
    if width < 100 or height < 100:
        width, height = root.winfo_screenwidth(), root.winfo_screenheight()
    state = (time_text, date_text, width, height)
    if state != last_state:
        layout(time_text, date_text, width, height)
        last_state = state
    root.after(1000, update)

if not window_id:
    root.bind('<Escape>', lambda event: root.destroy())
root.after(100, update)
root.mainloop()

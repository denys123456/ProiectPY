import tkinter as tk
from tkinter import messagebox
import winsound

root = tk.Tk()
root.title("Timer")
root.geometry("400x400")

tk.Label(root, text="Ore").pack()
hours = tk.Entry(root)
hours.pack()
hours.insert(0, "0")

tk.Label(root, text="Minute").pack()
minutes = tk.Entry(root)
minutes.pack()
minutes.insert(0, "0")

tk.Label(root, text="Secunde").pack()
seconds = tk.Entry(root)
seconds.pack()
seconds.insert(0, "0")

timer_label = tk.Label(root, text="00:00:00", font=("Arial", 32))
timer_label.pack(pady=20)
remaining = 0
running = False
after_id = None

def update_display():
    
    h = remaining // 3600
    m = (remaining % 3600) // 60
    s = remaining % 60

    timer_label.config(text=f"{h:02d}:{m:02d}:{s:02d}")

def countdown():
    global remaining, running, after_id

    after_id = None
    remaining -= 1
    update_display()

    if remaining > 0:
        after_id = root.after(1000, countdown)
    else:
        running = False
        winsound.MessageBeep()
        messagebox.showinfo("Timer", "Time expired.")

def start():
    global remaining, running, after_id

    if running:
        return

    if remaining == 0:
        try:
            h = int(hours.get())
            m = int(minutes.get())
            s = int(seconds.get())

            if h < 0 or m < 0 or s < 0 or m > 59 or s > 59:
                raise ValueError

            remaining = h * 3600 + m * 60 + s

            if remaining == 0:
                raise ValueError

        except ValueError:
            messagebox.showerror("Error", "Enter a valid time!")
            return

    running = True
    update_display()
    after_id = root.after(1000, countdown)

def pause():
    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

def reset():
    global remaining

    pause()
    remaining = 0
    update_display()

tk.Button(root, text="Start", command=start).pack()
tk.Button(root, text="Pause", command=pause).pack()
tk.Button(root, text="Reset", command=reset).pack()

root.mainloop()
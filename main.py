import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import winsound

root = tk.Tk()
root.title("GUI Timer")
root.geometry("520x520")
root.configure(bg="#111827")
root.resizable(False, False)

BG = "#111827"
WHITE = "#ffffff"
GRAY = "#9ca3af"
INPUT_BG = "#1f2937"
BLUE = "#4f46e5"

tk.Label(
    root, text="GUI Timer",
    bg=BG, fg=WHITE,
    font=("Segoe UI", 24, "bold")
).pack(pady=(20, 5))

tk.Label(
    root, text="Set your countdown",
    bg=BG, fg=GRAY,
    font=("Segoe UI", 11)
).pack()

input_frame = tk.Frame(root, bg=BG)
input_frame.pack(pady=20)

def create_input(name, column):
    tk.Label(
        input_frame, text=name,
        bg=BG, fg=GRAY
    ).grid(row=0, column=column)

    entry = tk.Entry(
        input_frame,
        width=6,
        font=("Segoe UI", 20),
        bg=INPUT_BG,
        fg=WHITE,
        insertbackground=WHITE,
        justify="center",
        relief="flat"
    )

    entry.grid(row=1, column=column, padx=10, pady=5)
    entry.insert(0, "0")

    return entry

hours = create_input("ore", 0)
minutes = create_input("Minute", 1)
seconds = create_input("Secunde", 2)

tk.Label(
    root, text="TIME REMAINING",
    bg=BG, fg=GRAY,
    font=("Segoe UI", 10)
).pack()

timer_label = tk.Label(
    root,
    text="00:00:00",
    bg=BG,
    fg=WHITE,
    font=("Segoe UI", 44, "bold")
)

timer_label.pack(pady=5)
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Timer.Horizontal.TProgressbar",
    troughcolor="#374151",
    background=BLUE,
    bordercolor=BG,
    lightcolor=BLUE,
    darkcolor=BLUE
)

progress = ttk.Progressbar(
    root,
    length=340,
    mode="determinate",
    style="Timer.Horizontal.TProgressbar"
)

progress.pack(pady=10)

remaining = 0
initialTime = 0
running = False
after_id = None

def update_display():
    h = remaining // 3600
    m = (remaining % 3600) // 60
    s = remaining % 60

    timer_label.config(text=f"{h:02d}:{m:02d}:{s:02d}")
    progress["value"] = remaining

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

def start(new=False):
    global remaining, running, after_id, initialTime

    if running and not new:
        return

    if remaining == 0 or new:
        try:
            h = int(hours.get())
            m = int(minutes.get())
            s = int(seconds.get())

            if h < 0 or m < 0 or s < 0 or m > 59 or s > 59:
                raise ValueError

            newTime = h * 3600 + m * 60 + s

            if newTime == 0:
                raise ValueError

            pause()

            remaining = newTime
            initialTime = remaining
            progress["maximum"] = remaining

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
    remaining = initialTime
    start()

def new_timer():
    start(True)

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=10)

def create_button(name, action, color, column):
    tk.Button(
        button_frame,
        text=name,
        command=action,
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        font=("Segoe UI", 11, "bold"),
        relief="flat",
        width=10,
        height=2,
        cursor="hand2"
    ).grid(row=0, column=column, padx=5)

create_button("Start", start, BLUE, 0)
create_button("Pause", pause, "#374151", 1)
create_button("Reset", reset, "#374151", 2)
create_button("New Timer", new_timer, BLUE, 3)


root.mainloop()
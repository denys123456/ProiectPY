import tkinter as tk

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

def countdown():
    global remaining, running

    if running:
        h = remaining // 3600
        m = (remaining % 3600) // 60
        s = remaining % 60

        timer_label.config(text=f"{h:02d}:{m:02d}:{s:02d}")

        if remaining > 0:
            remaining -= 1
            root.after(1000, countdown)
        else:
            running = False

def start():
    global remaining, running

    if running:
        return

    remaining = int(hours.get()) * 3600 + int(minutes.get()) * 60 + int(seconds.get())
    running = True
    countdown()

tk.Button(root, text="Start", command=start).pack()
root.mainloop()
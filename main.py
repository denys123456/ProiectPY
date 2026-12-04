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

timer_label = tk.Label(root, text="00:00:00", font=("Arial", 30))
timer_label.pack(pady=20)

root.mainloop()
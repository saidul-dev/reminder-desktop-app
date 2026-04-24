import tkinter as tk
import threading
from scheduler import run_scheduler
from storage import load_reminders, save_reminders

# ---------------- ADD REMINDER ----------------
def add_reminder():
    title = title_entry.get()
    desc = desc_entry.get()
    dt = time_entry.get()

    if not title or not dt:
        return

    reminders = load_reminders()

    reminders.append({
        "title": title,
        "description": desc,
        "datetime": dt,
        "done": False
    })

    save_reminders(reminders)

    title_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)
    time_entry.delete(0, tk.END)

# ---------------- UI ----------------
root = tk.Tk()
root.title("Reminder App (Separate)")
root.geometry("400x300")

tk.Label(root, text="Title").pack()
title_entry = tk.Entry(root, width=40)
title_entry.pack()

tk.Label(root, text="Short Description").pack()
desc_entry = tk.Entry(root, width=40)
desc_entry.pack()

tk.Label(root, text="Date & Time (YYYY-MM-DD HH:MM)").pack()
time_entry = tk.Entry(root, width=40)
time_entry.pack()

tk.Button(root, text="Add Reminder", command=add_reminder).pack(pady=10)

# ---------------- BACKGROUND THREAD ----------------
threading.Thread(target=run_scheduler, daemon=True).start()

root.mainloop()
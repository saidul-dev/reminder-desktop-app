from datetime import datetime
import time
from storage import load_reminders, save_reminders
from notifier import notify

def run_scheduler():
    while True:
        now = datetime.now()

        reminders = load_reminders()

        for r in reminders:
            reminder_time = datetime.strptime(r["datetime"], "%Y-%m-%d %H:%M")

            # trigger if same minute OR passed time but not notified
            if now >= reminder_time and not r.get("done", False):
                notify(r["title"], r["description"])
                r["done"] = True

        save_reminders(reminders)
        time.sleep(10)
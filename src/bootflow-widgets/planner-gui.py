#!/usr/bin/env python3

import subprocess
import sys
import uuid
from datetime import datetime
from pathlib import Path
from importlib.machinery import SourceFileLoader

library = SourceFileLoader(
    "planner_lib",
    str(Path(__file__).parent / "planner-lib.py")
).load_module()

def zenity(*arguments):
    result = subprocess.run(
        ["zenity", *arguments],
        text=True,
        capture_output=True,
    )
    return result.returncode, result.stdout.strip()

def add_event():
    now = datetime.now()

    code, output = zenity(
        "--forms",
        "--title=BootFlow Planner — Add Reminder",
        "--text=Create an appointment, alert, or to-do item",
        "--add-entry=Title",
        "--add-calendar=Date",
        "--add-entry=Time (HH:MM, 24-hour)",
        "--add-entry=Alert hours beforehand",
        "--add-entry=Notes",
        f"--day={now.day}",
        f"--month={now.month}",
        f"--year={now.year}",
        "--separator=|",
    )

    if code != 0:
        return

    parts = output.split("|")

    if len(parts) != 5:
        zenity(
            "--error",
            "--title=BootFlow Planner",
            "--text=The reminder form was incomplete."
        )
        return

    title, date_text, time_text, alert_text, notes = parts
    title = title.strip() or "Reminder"
    time_text = time_text.strip() or "09:00"
    alert_text = alert_text.strip() or "24"

    date_value = None

    for date_format in ("%m/%d/%Y", "%Y-%m-%d", "%d/%m/%Y"):
        try:
            date_value = datetime.strptime(
                date_text.strip(),
                date_format
            ).date()
            break
        except ValueError:
            pass

    if date_value is None:
        zenity(
            "--error",
            "--text=The selected date could not be read."
        )
        return

    try:
        time_value = datetime.strptime(time_text, "%H:%M").time()
        alert_hours = max(0.0, float(alert_text))
    except ValueError:
        zenity(
            "--error",
            "--text=Use HH:MM for time and a number for alert hours."
        )
        return

    event_time = datetime.combine(date_value, time_value)

    events = library.load_events()
    events.append({
        "id": str(uuid.uuid4()),
        "title": title,
        "when": event_time.isoformat(timespec="minutes"),
        "alert_hours": alert_hours,
        "notes": notes.strip(),
        "completed": False,
        "notified": False,
    })
    library.save_events(events)

    zenity(
        "--info",
        "--title=BootFlow Planner",
        "--text=Reminder saved successfully."
    )

def manage_events():
    events = library.load_events()
    active = []

    for event in events:
        if not event.get("completed"):
            active.append(event)

    active.sort(key=lambda item: item.get("when", ""))

    if not active:
        zenity(
            "--info",
            "--title=BootFlow Planner",
            "--text=There are no active reminders."
        )
        return

    rows = []

    for event in active:
        try:
            when = datetime.fromisoformat(event["when"])
            display_time = when.strftime("%Y-%m-%d %I:%M %p")
        except (KeyError, ValueError):
            display_time = "Invalid date"

        rows.extend([
            event.get("id", ""),
            display_time,
            event.get("title", "Reminder"),
            str(event.get("alert_hours", 24)),
        ])

    code, selected = zenity(
        "--list",
        "--title=BootFlow Planner — Manage",
        "--text=Select a reminder",
        "--column=ID",
        "--column=Date and time",
        "--column=Title",
        "--column=Alert hours",
        "--hide-column=1",
        "--print-column=1",
        "--width=780",
        "--height=480",
        *rows,
    )

    if code != 0 or not selected:
        return

    code, action = zenity(
        "--list",
        "--title=BootFlow Planner",
        "--text=Choose an action",
        "--column=Action",
        "Mark completed",
        "Delete",
        "Reset notification",
        "--height=270",
        "--width=360",
    )

    if code != 0:
        return

    updated = []

    for event in events:
        if event.get("id") != selected:
            updated.append(event)
            continue

        if action == "Mark completed":
            event["completed"] = True
            updated.append(event)
        elif action == "Reset notification":
            event["notified"] = False
            updated.append(event)
        elif action == "Delete":
            continue
        else:
            updated.append(event)

    library.save_events(updated)

def main():
    while True:
        code, choice = zenity(
            "--list",
            "--title=BootFlow Planner",
            "--text=Appointments, tasks, and reminder alerts",
            "--column=Choose an action",
            "Add reminder",
            "Manage reminders",
            "Exit",
            "--height=310",
            "--width=440",
        )

        if code != 0 or choice == "Exit":
            return
        if choice == "Add reminder":
            add_event()
        elif choice == "Manage reminders":
            manage_events()

if __name__ == "__main__":
    main()

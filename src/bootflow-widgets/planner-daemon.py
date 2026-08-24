#!/usr/bin/env python3

import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from importlib.machinery import SourceFileLoader

library = SourceFileLoader(
    "planner_lib",
    str(Path(__file__).parent / "planner-lib.py")
).load_module()

while True:
    events = library.load_events()
    changed = False
    now = datetime.now()

    for event in events:
        if event.get("completed") or event.get("notified"):
            continue

        try:
            when = datetime.fromisoformat(event["when"])
            alert_hours = float(event.get("alert_hours", 24))
        except (KeyError, TypeError, ValueError):
            continue

        alert_time = when - timedelta(hours=alert_hours)

        if alert_time <= now <= when:
            title = event.get("title", "BootFlow reminder")
            notes = event.get("notes", "")
            message = f"Scheduled for {when:%A, %B %d at %I:%M %p}"

            if notes:
                message += f"\n{notes}"

            subprocess.run([
                "notify-send",
                "--app-name=BootFlow Planner",
                "--icon=bootflow-logo",
                "--urgency=critical",
                "--expire-time=20000",
                f"Upcoming: {title}",
                message,
            ])

            event["notified"] = True
            changed = True

    if changed:
        library.save_events(events)

    time.sleep(60)

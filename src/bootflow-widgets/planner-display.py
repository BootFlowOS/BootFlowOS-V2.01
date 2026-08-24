#!/usr/bin/env python3

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from importlib.machinery import SourceFileLoader

library = SourceFileLoader(
    "planner_lib",
    str(Path(__file__).parent / "planner-lib.py")
).load_module()

events = library.load_events()
now = datetime.now()
upcoming = []

for event in events:
    if event.get("completed"):
        continue

    try:
        when = datetime.fromisoformat(event["when"])
    except (KeyError, TypeError, ValueError):
        continue

    if when >= now:
        upcoming.append((when, event))

upcoming.sort(key=lambda item: item[0])

if not upcoming:
    print("No upcoming reminders")
else:
    for when, event in upcoming[:5]:
        title = str(event.get("title", "Reminder")).replace("\n", " ")
        print(f"{when:%b %d  %I:%M %p}  {title}")

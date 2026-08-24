#!/usr/bin/env python3

import json
import os
import time
from pathlib import Path

state_file = Path(
    os.environ.get("XDG_CACHE_HOME", str(Path.home() / ".cache"))
) / "bootflow-network.json"
state_file.parent.mkdir(parents=True, exist_ok=True)

def active_interface():
    try:
        with open("/proc/net/route", encoding="utf-8") as routes:
            for line in routes.readlines()[1:]:
                fields = line.split()
                if len(fields) > 1 and fields[1] == "00000000":
                    return fields[0]
    except OSError:
        pass

    try:
        for path in Path("/sys/class/net").iterdir():
            if path.name != "lo":
                return path.name
    except OSError:
        pass

    return "lo"

def counters(interface):
    with open("/proc/net/dev", encoding="utf-8") as netdev:
        for line in netdev:
            if ":" not in line:
                continue
            name, values = line.split(":", 1)
            if name.strip() == interface:
                fields = values.split()
                return int(fields[0]), int(fields[8])
    return 0, 0

def human_rate(value):
    units = ["B/s", "KiB/s", "MiB/s", "GiB/s"]
    amount = max(0.0, float(value))

    for unit in units:
        if amount < 1024.0 or unit == units[-1]:
            return f"{amount:.1f} {unit}"
        amount /= 1024.0

def human_total(value):
    units = ["B", "KiB", "MiB", "GiB", "TiB"]
    amount = max(0.0, float(value))

    for unit in units:
        if amount < 1024.0 or unit == units[-1]:
            return f"{amount:.1f} {unit}"
        amount /= 1024.0

interface = active_interface()
received, transmitted = counters(interface)
now = time.time()

old = {}
try:
    old = json.loads(state_file.read_text(encoding="utf-8"))
except (OSError, ValueError):
    pass

elapsed = max(0.1, now - float(old.get("time", now)))
down = 0.0
up = 0.0

if old.get("interface") == interface:
    down = max(0, received - int(old.get("received", received))) / elapsed
    up = max(0, transmitted - int(old.get("transmitted", transmitted))) / elapsed

state_file.write_text(
    json.dumps({
        "time": now,
        "interface": interface,
        "received": received,
        "transmitted": transmitted,
    }),
    encoding="utf-8",
)

print(f"Interface: {interface}")
print(f"Download: {human_rate(down)}")
print(f"Upload: {human_rate(up)}")
print(f"Received: {human_total(received)}")
print(f"Sent: {human_total(transmitted)}")

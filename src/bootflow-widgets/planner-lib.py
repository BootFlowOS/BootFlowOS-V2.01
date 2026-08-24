#!/usr/bin/env python3

import json
import os
from pathlib import Path

def data_file():
    root = Path(
        os.environ.get(
            "XDG_DATA_HOME",
            str(Path.home() / ".local" / "share")
        )
    )
    path = root / "bootflow-planner" / "events.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

def load_events():
    path = data_file()

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (OSError, ValueError):
        return []

def save_events(events):
    path = data_file()
    temporary = path.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(events, indent=2),
        encoding="utf-8"
    )
    temporary.replace(path)

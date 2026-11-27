#!/usr/bin/env python3
"""Rebuild the Case Omega synthetic timeline from the supplied CSV log files.
All records are fictional training data. This script does not access real systems.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUTS = [
    ROOT / "Logs" / "system_events.csv",
    ROOT / "Logs" / "login_records.csv",
    ROOT / "Logs" / "network_activity.csv",
    ROOT / "Logs" / "incident_response_log.csv",
]
OUTPUT = ROOT / "Timeline" / "Rebuilt_Timeline.csv"

events = []
for path in INPUTS:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ts = row.get("timestamp_ist", "")
            host = row.get("host") or row.get("device") or row.get("team_or_host") or ""
            event = row.get("event_type") or row.get("activity") or row.get("event") or ""
            details = row.get("details") or row.get("account") or row.get("destination") or row.get("action") or ""
            events.append((ts, host, event, details, path.name))

events.sort(key=lambda x: x[0])
with OUTPUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp_ist", "host_or_team", "event", "details", "source_file"])
    writer.writerows(events)

print(f"Created {OUTPUT} with {len(events)} synthetic events.")

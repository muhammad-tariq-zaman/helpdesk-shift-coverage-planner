"""Find uncovered hours in a helpdesk shift roster, from a CSV.

Usage: python3 main.py sample-roster.csv
The CSV holds: agent, day, shift_start, shift_end (24-hour times).
Coverage is needed 08:00-20:00, Monday to Friday. Each hour in that
window is covered when at least one agent is on shift for the whole
hour. Days are listed in weekday order with their uncovered hours;
a day with no roster rows at all is listed as fully uncovered.
"""
import argparse
import csv
from collections import defaultdict

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
COVER_START = 8 * 60
COVER_END = 20 * 60


def to_minutes(value):
    hours, minutes = value.strip().split(":")
    return int(hours) * 60 + int(minutes)


def load_roster(path):
    shifts = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            shifts[row["day"].strip()].append(
                (to_minutes(row["shift_start"]), to_minutes(row["shift_end"])))
    return shifts


def uncovered_hours(shifts):
    uncovered = []
    for hour in range(COVER_START // 60, COVER_END // 60):
        start = hour * 60
        end = start + 60
        if not any(s <= start and e >= end for s, e in shifts):
            uncovered.append(hour)
    return uncovered


def merge_ranges(hours):
    ranges = []
    for hour in hours:
        if ranges and ranges[-1][1] == hour:
            ranges[-1][1] = hour + 1
        else:
            ranges.append([hour, hour + 1])
    return ranges


def fmt(hour):
    return f"{hour:02d}:00"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="roster CSV file")
    args = parser.parse_args(argv)
    shifts = load_roster(args.path)
    total_uncovered = 0
    gap_days = 0
    print("Shift coverage 08:00-20:00, Monday to Friday: 5 days")
    for day in DAYS:
        missing = uncovered_hours(shifts.get(day, []))
        if missing:
            total_uncovered += len(missing)
            gap_days += 1
            gaps = ", ".join(f"{fmt(s)}-{fmt(e)}" for s, e in merge_ranges(missing))
            noun = "hour" if len(missing) == 1 else "hours"
            print(f"{day}: GAP {gaps} ({len(missing)} {noun} uncovered)")
        else:
            print(f"{day}: covered 08:00-20:00")
    print(f"Total uncovered: {total_uncovered} hour(s) across {gap_days} day(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

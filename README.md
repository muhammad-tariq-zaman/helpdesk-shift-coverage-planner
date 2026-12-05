# helpdesk-shift-coverage-planner

Find uncovered hours in a helpdesk shift roster from a CSV: coverage needed 08:00-20:00, Monday to Friday, gaps listed by day.

Sample input is included (sample-roster.csv).

## How to run

```sh
python3 main.py sample-roster.csv
```

## Example output

```
Shift coverage 08:00-20:00, Monday to Friday: 5 days
Monday: GAP 12:00-13:00 (1 hour uncovered)
Tuesday: covered 08:00-20:00
Wednesday: GAP 08:00-09:00 (1 hour uncovered)
Thursday: covered 08:00-20:00
Friday: GAP 12:00-20:00 (8 hours uncovered)
Total uncovered: 10 hour(s) across 3 day(s).
```

Standard library only. Run the tests with `python3 -m unittest discover`.

#!/usr/bin/env python3
"""Print cumulative Lynis score deltas from a local log, without raw log text."""
import argparse
import re
from pathlib import Path

def score(lines):
    a = b = 0
    test = "UNKNOWN"
    seen = False
    rows = []
    for n, line in enumerate(lines, 1):
        m = re.search(r"Performing test ID ([A-Z]+-\d+)", line)
        if m:
            test = m.group(1)
        m = re.search(r"Currently having (\d+) points \(out of (\d+)\)", line)
        if not m:
            continue
        x, y = map(int, m.groups())
        delta = (y-b)-(x-a)
        if delta:
            rows.append((n, test, delta))
        a, b = x, y
        seen = True
    if not seen:
        raise ValueError("No score records found")
    return a, b, rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    try:
        with args.log.open(encoding="utf-8", errors="replace") as f:
            a, b, rows = score(f)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    for n, test, delta in rows:
        print(f"{n} {test} {delta:+d}")
    print(f"TOTAL: {a}/{b}; DEFICIT: {b-a}")
    print("Counter deltas are not guaranteed per-test causal attribution.")

if __name__ == "__main__":
    main()

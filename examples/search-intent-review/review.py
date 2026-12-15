"""Prioritise unexpected landing pages in a manually labelled search report."""

import argparse
import csv
from collections import Counter
from pathlib import Path

FIELDS = ("intent", "expected_path", "actual_path", "clicks", "impressions")


def read_report(source):
    reader = csv.reader(source, strict=True)
    if tuple(next(reader, [])) != FIELDS:
        raise ValueError("Expected this header: " + ",".join(FIELDS))

    totals, clicks, views = Counter(), Counter(), Counter()
    expected = {}
    for row in reader:
        if not row:
            continue
        line = reader.line_num
        if len(row) != len(FIELDS):
            raise ValueError(f"Line {line}: expected five fields")
        task, goal, page, n, m = (s.strip() for s in row)
        if not task or any(not s.isprintable() for s in (task, goal, page)):
            raise ValueError(f"Line {line}: use a task label and printable text")
        for path in (goal, page):
            if (not path.startswith("/") or path.startswith("//")
                    or any(c in path for c in " ?#\\")):
                raise ValueError(f"Line {line}: use paths like /support/ without queries or fragments")
        if expected.setdefault(task, goal) != goal:
            raise ValueError(f"Line {line}: conflicting expected paths for {task!r}")
        if not all(s.isascii() and s.isdecimal() for s in (n, m)):
            raise ValueError(f"Line {line}: counts must be non-negative whole numbers")
        n, m = int(n), int(m)
        if n > m:
            raise ValueError(f"Line {line}: clicks exceed impressions")
        totals[task] += n
        if goal != page and m:
            clicks[task, page] += n
            views[task, page] += m

    if not totals:
        raise ValueError("No data rows")
    return totals, expected, clicks, views


def review(source):
    totals, expected, clicks, views = read_report(source)
    yield f"{sum(clicks.values())} of {sum(totals.values())} clicks went to unexpected pages."
    for task, page in sorted(views, key=lambda k: (-clicks[k], -views[k], k)):
        count = clicks[task, page]
        share = f"{count}/{totals[task]} clicks" if totals[task] else "no clicks"
        yield f"{task} | {page} | {share}, {views[task, page]} impressions | expected {expected[task]}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Labelled UTF-8 CSV")
    args = parser.parse_args()
    try:
        with args.report.open(encoding="utf-8-sig", newline="") as source:
            for line in review(source):
                print(line)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

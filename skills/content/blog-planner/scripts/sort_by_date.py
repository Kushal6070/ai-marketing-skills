"""Sort a blog planner CSV ascending by its `date` column, in place.

Usage:
    python sort_by_date.py [path/to/blog-planner.csv]

Defaults to marketing/blog/blog-planner.csv (relative to the current directory).
Run it after appending rows so the planner stays in date order. The header is
preserved and quoting stays minimal so diffs remain small.
"""
import csv
import sys
from pathlib import Path

DEFAULT_PATH = Path("marketing/blog/blog-planner.csv")


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH
    if not path.exists():
        print(f"Planner not found: {path}", file=sys.stderr)
        return 1

    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header is None:
            print(f"Planner is empty: {path}", file=sys.stderr)
            return 1
        rows = [row for row in reader if row]

    if "date" not in header:
        print(f"No 'date' column in header: {header}", file=sys.stderr)
        return 1

    date_idx = header.index("date")
    rows.sort(key=lambda r: r[date_idx] if len(r) > date_idx else "")

    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)

    print(f"Sorted {len(rows)} rows by date in {path}.")
    if rows:
        print(f"  First: {rows[0][date_idx]}")
        print(f"  Last:  {rows[-1][date_idx]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

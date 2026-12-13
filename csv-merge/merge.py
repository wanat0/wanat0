"""Merge UTF-8 comma-separated reports with matching column names."""
import argparse
import csv
from pathlib import Path


def merge(folder, output):
    files = sorted(p for p in folder.glob("*.csv") if p.resolve() != output.resolve())
    if not files:
        raise ValueError("No CSV files found")
    columns = None
    counts = [0, 0]
    with output.open("x", encoding="utf-8-sig", newline="") as out:
        try:
            writer = csv.writer(out)
            for path in files:
                with path.open(encoding="utf-8-sig", newline="") as source:
                    rows = csv.reader(source, strict=True)
                    header = next(rows, [])
                    if not header or any(not name.strip() for name in header) or len(set(header)) != len(header):
                        raise ValueError(f"{path.name}: missing or duplicate column names")
                    if columns is None:
                        columns = header
                        writer.writerow(columns)
                    if set(header) != set(columns):
                        raise ValueError(f"{path.name}: columns differ from {files[0].name}")
                    order = [header.index(name) for name in columns]
                    counts[0] += 1
                    for row in rows:
                        if not row:
                            continue
                        if len(row) != len(header):
                            raise ValueError(f"{path.name}, line {rows.line_num}: wrong field count")
                        writer.writerow(row[i] for i in order)
                        counts[1] += 1
        except BaseException:
            out.close()
            output.unlink()
            raise
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        files, rows = merge(args.folder, args.output)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(f"Merged {files} files, {rows} rows into {args.output}")

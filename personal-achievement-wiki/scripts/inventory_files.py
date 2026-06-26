#!/usr/bin/env python3
import csv
import datetime
import pathlib
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: inventory_files.py <folder>", file=sys.stderr)
        return 2
    root = pathlib.Path(sys.argv[1]).expanduser().resolve()
    if not root.exists():
        print(f"not found: {root}", file=sys.stderr)
        return 1
    writer = csv.writer(sys.stdout)
    writer.writerow(["relative_path", "suffix", "size_bytes", "modified_iso"])
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        if "_wiki" in path.relative_to(root).parts:
            continue
        stat = path.stat()
        writer.writerow([
            str(path.relative_to(root)),
            path.suffix.lower(),
            stat.st_size,
            datetime.datetime.fromtimestamp(stat.st_mtime).isoformat(timespec="seconds"),
        ])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

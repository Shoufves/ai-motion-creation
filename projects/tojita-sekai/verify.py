"""Verify a complete unpacked release. No network or external packages."""
import csv
import hashlib
from pathlib import Path


def inspect(root):
    rows = []
    with (root / "SHA256SUMS").open(encoding="utf-8") as fp:
        for line in fp:
            digest, name = line.rstrip("\r\n").split("  ", 1)
            path = (root / name).resolve()
            if not path.is_relative_to(root):
                raise ValueError(name)
            h = hashlib.sha256()
            with path.open("rb") as data:
                for block in iter(lambda: data.read(1024 * 1024), b""):
                    h.update(block)
            if h.hexdigest() != digest:
                raise ValueError("Checksum mismatch: " + name)
            rows.append(name)
    with (root / "edit.csv").open(encoding="utf8", newline="") as fp:
        edit = list(csv.DictReader(fp))
    ends, totals, count = [0, 0], [0, 0], [0, 0]
    for row in edit:
        k, a, b = int(row["channel"])-2, int(row["start"]), int(row["end"])
        if k not in (0, 1) or not (ends[k] <= a < b <= 12570):
            raise ValueError(row)
        if row["path"] not in rows:
            raise ValueError("Not in release manifest: " + row["path"])
        ends[k] = b
        count[k] += 1
        totals[k] += b-a
    if count != [10, 9] or totals != [12570, 2047] or "Tojita-Sekai.blend" not in rows:
        raise ValueError("Incomplete edit")
    print("OK:", len(rows), "files | 12570 frames | 9 revisions (2047 frames)")


if __name__ == "__main__":
    inspect(Path(__file__).resolve().parent)

"""Find the base shot and, if present, the selected revision for a global frame."""
import argparse
import csv
from fractions import Fraction
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
END = 12570
FPS = 30


def parse_frame(text):
    if re.fullmatch(r"[Ff]?[0-9]+", text):
        f = int(text.lstrip("Ff"))
    else:
        match = re.fullmatch(r"([0-9]+):([0-5][0-9](?:\.[0-9]+)?)", text)
        if not match:
            raise argparse.ArgumentTypeError("Use F4570 or mm:ss[.sss]")
        minutes, seconds = match.groups()
        # A displayed timestamp belongs to the frame whose exposure contains it.
        f = int(FPS * (60 * int(minutes) + Fraction(seconds)))
    if not 0 <= f < END:
        raise argparse.ArgumentTypeError("Outside the edit: 0 <= F < 12570")
    return f


def layers(f):
    with (HERE / "edit.csv").open(encoding="utf8", newline="") as file:
        return sorted(
            (r for r in csv.DictReader(file) if int(r["start"]) <= f < int(r["end"])),
            key=lambda r: int(r["channel"]),
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("position", type=parse_frame, help="e.g. F4570, 02:32, 04:35.500")
    f = parser.parse_args().position
    minute, remainder = divmod(f, 60 * FPS)
    second, frame = divmod(remainder, FPS)
    print(f"F{f} | {minute:02d}:{second:02d}:{frame:02d} @ {FPS} fps | sample {1470*f} @ 44100 Hz")
    active = layers(f)
    for r in active:
        print(f"{'*' if r is active[-1] else ' '} V{r['channel']}  {r['path']}  "
              f"local F{f-int(r['start'])}  [{r['start']}, {r['end']})")


if __name__ == "__main__":
    main()

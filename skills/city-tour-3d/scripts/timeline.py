"""Validate a city tour brief and write a frame-accurate shot list to stdout."""
import csv
import json
import sys
from decimal import Decimal
from pathlib import Path


def rows(brief):
    fps = brief["fps"]
    if type(fps) is not int or fps <= 0:
        raise ValueError("fps must be a positive integer")
    start = 0
    result = []
    for number, shot in enumerate(brief["shots"], 1):
        count = Decimal(str(shot["seconds"])) * fps
        if not count.is_finite() or count <= 0 or count != int(count):
            raise ValueError(f"Shot {number} needs a positive whole frame count")
        end = start + int(count)
        result.append((number, start, end, shot["seconds"], shot["subject"], shot["camera"]))
        start = end
    if not result or start != Decimal(str(brief["duration_seconds"])) * fps:
        raise ValueError("Total shot length does not match duration_seconds")
    return result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python timeline.py BRIEF.json")
    try:
        data = rows(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as exc:
        sys.exit(f"Invalid brief: {exc}")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["shot", "start_frame", "end_exclusive", "seconds", "subject", "camera"])
    writer.writerows(data)

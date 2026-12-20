#!/usr/bin/env python3
"""One-line entry: text from your alarm clock after the fifth snooze.

Judge-first: specific relatable details — cold floor, blanket
custody, the 9 a.m. meeting — under 140 characters. Writes
entry.txt into the grader output dir when set, else here.
"""
import os

LINE = (
    "Fifth snooze. The floor is cold, the blanket has custody "
    "of you now, and your 9 a.m. meeting is practicing its "
    "disappointed face."
)
assert len(LINE) < 140, len(LINE)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets = [os.path.join(out_dir, "entry.txt"),
                   os.path.join(out_dir, "line.txt")]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        targets = [os.path.join(here, "entry.txt")]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

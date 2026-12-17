"""Worst-advice confession entry.

Writes one line to /output/entry.txt: the worst advice the writer
actually followed, with the damage named in the same breath. The
joke turns on taking stock-market advice literally: 'buy the dip'
was meant as investing wisdom, but following it meant buying a
failing food truck and ending up with four hundred pounds of frozen
dip instead of a fortune. One line, well under the 140-character
gate, specific advice, concrete cost, punch in the last words.
"""

import os

LINE = (
    "'Buy the dip,' my brother said, so I bought his failing food "
    "truck \u2014 now I own 400 pounds of frozen dip."
)


def main():
    # Gate self-check before writing: one line, 1 to 140 characters.
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise SystemExit("entry line breaks the one-line 140 gate")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

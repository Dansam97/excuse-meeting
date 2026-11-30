"""Entry for make.fun bounty
u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334:
one line, the funniest excuse for skipping a meeting.

Writes the winning line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt) and fails loudly if the line leaves
the 1-140 character single-line gate.
"""

import os

LINE = "I got stuck in the elevator with a man practicing his saxophone and I couldn't leave."


def main():
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("entry out of gate: length %d not in 1-140" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry out of gate: contains a line break")
    if LINE != LINE.strip() or not LINE.strip():
        raise SystemExit("entry out of gate: blank or surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

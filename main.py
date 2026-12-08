#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — Variant A.

The CAPTCHA as a suspicious bouncer/clerk: it doubts the human's
humanity from the way they moved the mouse and clicked.
"""

import os

# v8 (final): v7 tightened — same paradox + goalposts, two chars leaner.
LINE = "You clicked \"I'm not a robot\" too fast to be human and too slow to be a robot, so please click again, but slower \u2014 no, not that slow."


def main() -> None:
    text = LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()

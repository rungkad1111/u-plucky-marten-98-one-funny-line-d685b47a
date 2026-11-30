#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes a single original one-liner to /output/entry.txt.

The line was written against the published judge brief: a genuine
joke with a setup and a payoff, a surprise twist that lands in the
last words, fresh wording (no stock joke, no familiar format), every
word earning its place, and a rhythm that carries when read aloud.
"""

import os

LINE = "My therapist says I use humour to deflect. I told her that's the funniest thing she's ever said."


def main():
    # Self-check the published gate before writing: UTF-8 text of
    # 1 to 200 characters, not only white space.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

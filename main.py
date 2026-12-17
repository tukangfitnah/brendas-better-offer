# SPDX-License-Identifier: 0BSD
"""A house cat's one-line resignation letter.

Writes the entry for make.fun's "The Cat's One-Line Resignation Letter"
bounty to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (``/output`` by default).

The note is played straight, like a real resignation left on the
kitchen table: a formal address, an effective date, and one precise
grievance -- a bowl found half-empty at 6:04 a.m. The sting is the
last clause: Brenda next door has already made a better offer, so
the cat is not bluffing and management has already lost.

The line is a constant, so every run writes identical bytes.
Standard library only, no network.
"""

import os

# Intent: the grievance is tiny and timestamped, the consequence is
# already signed next door -- that gap is the whole joke, so the line
# ends on "offer" and explains nothing after it.
LINE = (
    "Dear Management, I resign effective immediately: my bowl was "
    "half-empty at 6:04 a.m., and Brenda next door has already made "
    "a better offer."
)

MAX_CHARS = 200
MAX_WORDS = 25


def main() -> None:
    # Gate and brief, checked before writing: UTF-8 text of 1-200
    # characters, not only white space, one line, at most 25 words.
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} characters"
    assert len(LINE.split()) <= MAX_WORDS, f"entry is {len(LINE.split())} words"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line -- make.fun entry.

Writes one plain-text line, a text message a thirsty houseplant
sends its owner after a week without water, to /output/entry.txt
(the path the program/v1 harness gates on: UTF-8 text of 1 to
140 characters; the judge brief also caps the line at 20 words).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above: the text-message scene
# wants the plant's own evidence, not a pun. "Day 7" puts the
# week of neglect in the first two words, cracking soil is the
# thirst felt from the plant's side, and the line ends on its
# strongest word -- "evidence" -- which quietly turns the
# windowsill into a crime scene the owner has to water.
LINE = "Day 7. My soil cracks when I breathe now. Water the evidence."

MAX_CHARS = 140
MAX_WORDS = 20


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(f"entry line is {len(text.split())} words, cap is {MAX_WORDS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars, {len(text.split())} words -> {path})")


if __name__ == "__main__":
    main()

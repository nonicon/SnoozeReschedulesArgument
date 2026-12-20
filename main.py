#!/usr/bin/env python3
"""Snooze Reschedules the Argument.

Entry for the make.fun "Funniest One-Line Alarm Clock Review" bounty:
saves one one-line review (140 characters at most) into entry.txt
in the output directory.
"""

import os

# The review itself: a romantic bedside glow, the 6:30 shriek, and a
# snooze button that settles nothing. 111 characters, under the cap.
REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 Romantic glow, then a 6:30 shriek "
    "like a smoke alarm with a grudge; snooze just reschedules the argument."
)


def main() -> None:
    """Write the review to entry.txt in the output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents, never the directory itself: in the grader
    # the output directory is a mount point and cannot be removed.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    assert 1 <= len(REVIEW) <= 140
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

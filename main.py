"""Write the entry line for make.fun's "Your Houseplant's One-Line Review of You" bounty.

The line is the plant's own performance review of its caretaker, in the
plant's voice first: watered twice in 41 days, dragged to three different
windows in one week, and still expected to photosynthesise. The neglect is
counted, the consequence is the plant's verdict — one star — and the line
ends on a concrete image, the last leaf held hostage, rather than a comment.
That follows the winner rules: a real micro-scene, one specific twist, an
odd exact count, and a verdict with teeth as the landing. The plant is the
judge here, not the human apologising for it.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "Watered twice in 41 days, dragged to three different windows in one week, and still expected to photosynthesise: one star, and I am holding my last leaf hostage."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if LINE.count(".") != 1:
        sys.exit("line must be exactly one sentence")
    if not 1 <= len(LINE) <= 199:
        sys.exit("line must be no longer than 199 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")

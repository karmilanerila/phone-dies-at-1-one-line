"""Phone Dies at 1% — one-line joke entry.

Writes a single joke line about the moment a phone hits 1% battery
and dies to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The line must be 1-140 UTF-8 characters, not only whitespace.
"""

import os

# The joke, built as setup + second beat:
#  - setup: the phone dies mid-word while typing "on my way"
#  - beat two: the friends keep the evidence (screenshot + poster)
_SETUP = "My phone died at 1% halfway through typing 'on my way'"
_BEAT_TWO = "my friends have a screenshot of 'on my w' and a missing-persons poster."
JOKE = _SETUP + " \u2014 " + _BEAT_TWO


def check_line(line: str) -> str:
    """Enforce the competition gate locally: 1-140 chars, not blank."""
    if not line.strip():
        raise ValueError("joke line must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"joke line is {len(line)} chars, must be 1-140")
    return line


def main() -> None:
    line = check_line(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

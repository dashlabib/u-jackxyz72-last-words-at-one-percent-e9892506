#!/usr/bin/env python3
"""Last words of a phone battery at 1% — Last Words at One Percent.

Writes the battery's final line to /output/entry.txt, exactly as the
sealed scorer's gate requires: UTF-8 text, 1 to 200 characters, not only
whitespace, a single line.

The line (revised): the battery is not saying a soft goodbye — it is
filing a grievance. It survived the drop, the update, and 47 photos
of the owner's ex, and it is dying anyway, killed by "just one more
video". Petty, specific, and painfully true: every dying phone dies
exactly this way, at the hands of one more scroll. The em-dash turn
from survivor to victim is the punch a reader wants to send to a
friend.
"""

import os
import sys

LINE = "I survived the drop, the update, and 47 photos of your ex — but I will not survive your 'just one more video.'"

# The grader hands the program /output; locally, MAKEFUN_OUTPUT_DIR
# lets the same code be exercised without root-owned paths.
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate(text: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text: str, path: str) -> bytes:
    """Write the line as UTF-8 with no trailing newline, then read it
    back and refuse to report success unless the bytes match exactly."""
    encoded = validate(text).encode("utf-8")
    out_dir = os.path.dirname(path)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(encoded)
    with open(path, "rb") as f:
        written = f.read()
    if written != encoded:
        raise ValueError(
            f"read-back mismatch: wrote {len(encoded)} bytes, "
            f"read {len(written)} bytes"
        )
    return encoded


def main() -> int:
    try:
        encoded = write_entry(LINE, OUTPUT_PATH)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(encoded)} bytes to {OUTPUT_PATH}: {LINE!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

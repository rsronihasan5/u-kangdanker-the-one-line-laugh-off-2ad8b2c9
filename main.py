"""The One-Line Laugh-Off — make.fun entry.

Writes one original funny line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when set for local testing).

The line was chosen at build time from 10 candidates, strict-judged
against the published judge brief (laugh first, then twist, tightness,
freshness, first-read landing). Python 3 standard library only.
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "I told my smart speaker to play something relaxing; "
    "it played my bank statement as an audiobook, "
    "narrated by my overdraft."
)


def validate_entry(text):
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not 1 <= len(text) <= MAX_CHARS:
        return "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
    return None


def main():
    error = validate_entry(LINE)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1
    # Confirm the line is encodable as UTF-8 before touching the disk.
    try:
        encoded = LINE.encode("utf-8")
    except UnicodeEncodeError as exc:
        print("gate failed: entry is not valid UTF-8: %s" % exc, file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    # Read back and confirm exactly what was written, so a partial or
    # mangled write can never pass silently.
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            print("gate failed: entry.txt on disk differs from the line",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

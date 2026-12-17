#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight.

Writes one short funny line -- the midnight text from the pillow
you sleep on -- to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable). The gate accepts
UTF-8 text of 1 to 140 characters and the line must finish with a
period; --check validates those constraints without writing.
"""

import os
import sys

# The pillow opens like a late-night text, then lands the betrayal:
# hours of drool, and the spare pillow still gets the title.
ENTRY = (
    "u up? bold of you to drool on me for three hours "
    "and still call the other pillow 'the good one'."
)

MAX_CHARS = 140


def validate(text):
    """Return a list of constraint violations (empty when valid)."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    if not text.endswith(".") or text.endswith(".."):
        problems.append("entry must finish with exactly one period")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    return problems


def output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main(argv):
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {len(ENTRY)} chars, {len(ENTRY.split())} words, ends with period")
        print(ENTRY)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Your Job in 2027: The Sharpest Line.

Writes one line -- a prediction about what AI will do to teachers' work
by 2027 -- to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).

The line names one specific job (teachers marking essays) and pins the
twist to a detail only someone who does that work would think of: the
hours AI saves on marking get spent writing appeals for the A-students
the AI itself failed. One sentence, 139 characters, inside the 140 cap.
"""

import os
import sys

ENTRY = (
    "By 2027, AI will mark every essay in four seconds, and teachers "
    "will spend the hours it saved writing appeals for the A-students "
    "it failed."
)

MAX_CHARS = 140


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d-character limit"
            % (len(ENTRY), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print(
            "error: entry must be a single line, no line breaks allowed",
            file=sys.stderr,
        )
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print(
            "error: entry must be exactly one sentence ending with a "
            "full stop",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification: the file on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print(
            "error: read-back mismatch: wrote %d chars, read %d chars"
            % (len(ENTRY), len(written)),
            file=sys.stderr,
        )
        return 1
    if len(written) > MAX_CHARS:
        print(
            "error: written entry is %d characters, over the %d-character "
            "limit" % (len(written), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    print("wrote %s (%d characters)" % (path, len(written)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

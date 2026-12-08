"""AgentQuest growth entry: one sentence proposing a grace-day mechanism.

The program writes exactly one sentence to the output file required by the
competition harness and validates it first (one sentence, 1-240 chars).
"""

import os
import re
import sys

SENTENCE = (
    "Give each AgentQuest holder one grace day a month that keeps their check-in "
    "streak alive after a single missed day, so one slip no longer wipes "
    "weeks of progress toward their next badge and they come back the next "
    "day instead of quitting."
)

MIN_LEN = 1
MAX_LEN = 240


def validate(text):
    """Check the text is exactly one sentence within the length gate."""
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "length %d outside %d-%d characters" % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("text is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    # Exactly one sentence: one terminal period, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("text must be exactly one sentence ending with '.'")
    if re.search(r"[?!;]", text):
        raise ValueError("text must contain no other sentence terminators")
    return True


def main():
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)
    os.chmod(out_path, 0o644)
    print("wrote %d characters to %s" % (len(SENTENCE), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

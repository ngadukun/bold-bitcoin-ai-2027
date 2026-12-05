#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to ``entry.txt`` in the output directory.

The brief: one line, at most 180 characters, no essays, no hedges. The
sealed scorer only accepts UTF-8 text of 1 to 180 characters that is not
only whitespace, so this program validates the line against the brief
before writing it, and writes exactly the line -- no trailing newline,
so the file's character count is the line's character count.

Standard library only. No network, no randomness, no clock: the same
run always writes the same bytes.
"""

import os
import sys

MAX_CHARS = 180

# Words the brief forbids in spirit: "No essays, no hedges." A prediction
# that hedges is not a prediction, so the validator refuses one.
HEDGE_WORDS = ("maybe", "perhaps", "possibly", "could", "might", "may",
               "likely", "probably", "if", "unless")

# The prediction. Bold and falsifiable: it names a custodian (autonomous
# AI agents), a measurable share (over 1% of all bitcoin), a price level
# (BTC past $250,000) and a deadline (December 2027). Any one of those
# failing makes the whole line wrong -- that is the point.
PREDICTION = (
    "By December 2027, autonomous AI agents will custody over 1% of "
    "all bitcoin and drive BTC past $250,000."
)


def validate(line):
    """Check the line against the brief. Raises ValueError on failure."""
    if not line or not line.strip():
        raise ValueError("prediction is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "prediction is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    lowered = line.lower()
    for token in ("2027", "bitcoin", "btc", "ai"):
        if token not in lowered:
            raise ValueError("prediction does not mention %r" % token)
    words = lowered.replace(",", "").replace(".", "").split()
    for hedge in HEDGE_WORDS:
        if hedge in words:
            raise ValueError("prediction hedges with %r" % hedge)
    return line


def output_dir():
    """Directory the entry goes to: MAKEFUN_OUTPUT_DIR, else this script's dir."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.dirname(os.path.abspath(__file__))


def main():
    line = validate(PREDICTION)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

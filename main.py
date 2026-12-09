"""Late Again: one-line excuse entry.

Writes a single believable but funny excuse sentence to
``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (default ``/output``).

Gate rules honoured here:
- exactly one sentence, 1-140 characters long;
- a single terminating period and no newline inside the sentence;
- a concrete, unexpected twist (building / lift / neighbour detail),
  with no animals-as-culprit and no alarm-or-maps cliché.
"""

import os
import sys

# The excuse itself. Kept as one constant so the output is
# deterministic: every run writes byte-identical text.
EXCUSE = (
    "Lift kami tertahan 12 menit di lantai 7 karena tetangga "
    "memindahkan koi ke unit sebelah, satu ember cat bekas sekali jalan."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(sentence: str) -> None:
    """Raise ValueError unless the sentence satisfies the gate."""
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"length {len(sentence)} outside 1-140 chars")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must not contain a newline")
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a single period")
    if sentence.count(".") != 1:
        raise ValueError("sentence must contain exactly one period")
    if sentence.strip() != sentence:
        raise ValueError("sentence must not have surrounding whitespace")


def main() -> int:
    """Validate the excuse and write it to OUTPUT_DIR/entry.txt."""
    validate(EXCUSE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {output_path} ({len(EXCUSE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

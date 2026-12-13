"""Human review entry, fourth iteration, for the make.fun bounty.

One single-sentence product review of being a human, 25 words
or fewer, closing with a star rating that is part of the joke.

Why a new line: the standing third entry (two nostrils, one
always on break) ranked 946 of 4407 in round 3, down from the
second entry (a bitten cheek swelling into the teeth's path,
framed as a self-renewing subscription) at 271 of 4030 in
round 2. The live lesson is that a self-renewing escalation
loop with an exact bodily detail beat a one-step swap, and the
nostril premise reads crowded in a field this size.

This challenger restores the loop on a fresh exact moment:
scratch a mosquito bite and ten seconds of relief returns as
a bigger itch, with interest. The finance-trap frame mirrors
what the cheek line proved live, and the tag (predatory
lending) is the disappointed customer's verdict on the same
defect: the fix itself is the trap.

Gate record: human-gate-1105-dec13.md. The challenger had to
beat the standing line on a dev rubric and on a fresh held-out
rubric with different criteria, with no criterion regressing,
before it could replace it. It won both against the standing
line (dev 23-21, held-out 24-22) and also beat the cheek
reference on both. Weakest leg, honestly: scratch-itch is a
familiar observation, so freshness rests on the interest and
predatory-lending metaphor plus the timed detail; if the
field carries many itch lines, that score falls first.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes
exactly, including the pinned length and word count.
"""

import os
import sys

ENTRY = (
    "Being human: scratch a mosquito bite and ten seconds "
    "of relief returns as a bigger itch, with interest: "
    "1 star, predatory lending."
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 130
PINNED_WORDS = 22
MAX_WORDS = 25
MAX_CHARS = 180

REQUIRED_PHRASES = (
    "Being human: scratch a mosquito bite",
    "ten seconds of relief returns",
    "a bigger itch, with interest:",
    "1 star, predatory lending.",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be between 1 and 180 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError("entry must be 25 words or fewer")
    if word_count != PINNED_WORDS:
        raise ValueError("entry word count is pinned")
    if "1 star," not in text:
        raise ValueError("entry must close with a star rating")
    if not text.endswith("predatory lending."):
        raise ValueError("entry must end on the rating tag")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    """Write the validated entry, then read it back byte for byte."""
    entry_bytes = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(entry_bytes)
    with open(OUTPUT_PATH, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != entry_bytes:
        raise RuntimeError("read-back verification failed")
    if read_back_bytes.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(read_back_bytes) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not pinned length")
    return 0


if __name__ == "__main__":
    sys.exit(main())

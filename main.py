"""One-line review of being human (v4) for the make.fun bounty.

Iteration history
-----------------
v3 (the nostril line) placed 946/4407 in round 3, down from v2 (the
cheek line) at 271/4030 in round 2, so v4 restores the loop structure
that carried the earlier entry: a small action, a brief relief, and a
worse return of the original problem. Here the loop is scratching a
mosquito bite, enjoying ten seconds of relief, and getting a bigger
itch back, framed as a loan repaid with interest and closed with the
verdict tag "predatory lending".

The swap gate for this revision was dev 23-21 and held-out 24-22 in
favour of the new line over the standing entry, so both sets agreed
before the swap was allowed. The weakest leg is
the familiar scratch-itch premise: the observation itself is common,
so the line has to earn its place through the lending frame, the
interest escalation, and the closing star rating rather than novelty
of subject matter.

The program is deterministic and standard-library only. It validates
the pinned entry text and writes it, with no trailing newline, to
/output/entry.txt, then reads the file back and verifies the bytes.
"""

from pathlib import Path

ENTRY = (
    "Being human: scratch a mosquito bite and ten seconds of relief "
    "returns as a bigger itch, with interest: 1 star, predatory lending."
)

OUTPUT_PATH = Path("/output/entry.txt")

PINNED_LENGTH = 130
PINNED_WORDS = 22
MAX_LENGTH = 180
MAX_WORDS = 25

REQUIRED_PHRASES = (
    "Being human:",
    "scratch a mosquito bite",
    "ten seconds of relief",
    "bigger itch, with interest:",
    "1 star, predatory lending.",
)

CLOSING_TAG = "predatory lending."
STAR_RATING = "1 star"


def validate(entry: str) -> None:
    """Raise ValueError if the entry breaks any pinned or format rule."""
    if len(entry) != PINNED_LENGTH:
        raise ValueError(
            f"entry must be exactly {PINNED_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry exceeds the {MAX_LENGTH}-character cap")

    words = entry.split()
    if len(words) != PINNED_WORDS:
        raise ValueError(
            f"entry must be exactly {PINNED_WORDS} words, got {len(words)}"
        )
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry exceeds the {MAX_WORDS}-word cap")

    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must not contain a newline")
    if "\t" in entry:
        raise ValueError("entry must not contain a tab")
    if "  " in entry:
        raise ValueError("entry must use single spaces between words")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII")

    # Single sentence: exactly one full stop, at the very end, and no
    # other sentence-ending punctuation anywhere in the line.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be a single sentence ending in '.'")
    if "!" in entry or "?" in entry:
        raise ValueError("entry must not contain '!' or '?'")

    # Required phrases must all be present, in the given order.
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = entry.find(phrase, position + 1)
        if found == -1:
            raise ValueError(f"required phrase missing or out of order: {phrase!r}")
        position = found

    # The star rating belongs in the final quarter of the line, as the
    # closing verdict rather than an opening label.
    rating_at = entry.find(STAR_RATING)
    if rating_at == -1:
        raise ValueError("star rating is missing")
    if rating_at < (3 * len(entry)) // 4:
        raise ValueError("star rating must sit in the final quarter")

    if not entry.endswith(CLOSING_TAG):
        raise ValueError(f"entry must end with the tag {CLOSING_TAG!r}")


def main() -> None:
    validate(ENTRY)
    payload = ENTRY.encode("ascii")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)

    # Read back and verify: exact bytes, exact length, no trailing newline.
    written = OUTPUT_PATH.read_bytes()
    if written != payload:
        raise ValueError("read-back bytes do not match the entry")
    if len(written) != PINNED_LENGTH:
        raise ValueError(f"written file must be {PINNED_LENGTH} bytes")
    if written.endswith(b"\n"):
        raise ValueError("written file must not end with a newline")

    print(
        f"Wrote {len(written)} bytes ({PINNED_WORDS} words, "
        f"no trailing newline) to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()

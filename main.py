"""The Alarm Clock's Funniest Excuse.

Writes the alarm clock's one-line excuse to /output/entry.txt:
one line of plain text, at most 100 characters.
"""

from pathlib import Path

# The entry, kept as separate segments so each piece is easy to review
# and the assembled line can be checked segment by segment.
SEGMENTS = (
    "I rang on time \u2014 ",
    "you just sleep-talked 'five more minutes' ",
    "and I took it as a direct order.",
)

EXPECTED_LENGTH = 91
MAX_LENGTH = 100


def build_entry() -> str:
    """Assemble the segments and validate the one-line excuse."""
    text = "".join(SEGMENTS).strip()
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, expected {EXPECTED_LENGTH}"
        )
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry exceeds {MAX_LENGTH} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()

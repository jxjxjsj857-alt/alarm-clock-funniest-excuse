"""The Alarm Clock's Funniest Excuse.

Writes the alarm clock's one-line excuse to /output/entry.txt:
one line of plain text, at most 100 characters.
"""

from pathlib import Path

PART_A = "I rang on time \u2014 "
PART_B = "you just sleep-talked 'five more minutes' "
PART_C = "and I took it as a direct order."

ENTRY = PART_A + PART_B + PART_C


def main() -> None:
    text = ENTRY.strip()
    assert len(text) == 91, f"entry is {len(text)} characters, expected 91"
    assert "\n" not in text, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()

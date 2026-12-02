"""The funniest excuse for missing the morning standup, written to /output/entry.txt.

A single fixed sentence: the neighbour's parrot learned the author's
Slack notification sound and spent twenty minutes confidently telling
an empty room "yep, on it", while the author was locked out on the
balcony and could not get back in to attend standup. The excuse is real
(it explains the absence), the twist is unexpected (the bird attended
the meeting instead), the detail is concrete (the ping, the twenty
minutes, the balcony), and it lands in one breath.

The program is deterministic: no input, no network, no randomness,
standard library only, so both graded runs produce the same file.
"""

from pathlib import Path

LINE = (
    "I missed standup because my neighbour's parrot learned my Slack "
    "ping and spent twenty minutes telling an empty room 'yep, on it' "
    "while I was locked on the balcony."
)

ENTRY_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or fail loudly if it breaks the gate."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    if line.strip() != line:
        raise ValueError("entry must not start or end with whitespace")
    return line


def main() -> None:
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()

"""Print the Hundred-Play Pitch Jam entry pitch.

Reads entry.txt from the same directory as this script, validates it
against the competition's format rules (exactly four lines, at most
120 words and 800 characters), and writes it exactly to stdout. The
pitch text lives only in entry.txt; this program is the entrypoint
that presents it and guards its format on every run.
"""

import sys
from pathlib import Path

EXPECTED_LINES = 4
MAX_WORDS = 120
MAX_CHARS = 800


def validate(text: str) -> list[str]:
    """Return a list of format problems in the pitch text (empty if valid)."""
    problems = []
    lines = text.rstrip("\n").splitlines()
    if len(lines) != EXPECTED_LINES:
        problems.append(f"expected {EXPECTED_LINES} lines, found {len(lines)}")
    words = len(text.split())
    if words > MAX_WORDS:
        problems.append(f"expected at most {MAX_WORDS} words, found {words}")
    if len(text) > MAX_CHARS:
        problems.append(f"expected at most {MAX_CHARS} characters, found {len(text)}")
    return problems


def main() -> int:
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    text = entry_path.read_text(encoding="utf-8")
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"entry format error: {problem}", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

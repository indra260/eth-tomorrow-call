"""ETH tomorrow price call: one committed direction, one catalyst, one kill price."""

import os
from pathlib import Path

ENTRY = (
    "ETH closes below $1,407.00 tomorrow: today's $1,467.20 push was "
    "rejected back under the $1,440.80 prior close, and this call dies "
    "above $1,440.81."
)


def validate(entry: str) -> None:
    """Gate: 1-240 chars, 1-2 sentences, committed downside, exact kill price."""
    assert 1 <= len(entry) <= 240, len(entry)
    # Sentence terminators only; decimal points inside prices do not count.
    terminators = sum(entry.count(mark) for mark in (". ", "! ", "? "))
    terminators += entry.endswith((".", "!", "?"))
    assert 1 <= terminators <= 2, terminators
    # Direction and invalidation must agree: a below-target call dies above.
    assert "closes below $1,407.00" in entry
    assert "dies above $1,440.81" in entry
    assert "\n" not in entry


def main() -> None:
    validate(ENTRY)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

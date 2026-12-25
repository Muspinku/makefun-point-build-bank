"""Point. Build. Beat. Bank. — one-line pitch entry.

Writes the single tagline for the make.fun One-Line Pitch contest
to /output/entry.txt, exactly as entered: one line, under the
140-character limit, pitching an agent that wins bounties.
"""

import os

TAGLINE = (
    "Point. Build. Beat. Bank. "
    "This agent turns make.fun bounties into USDC while you sleep."
)


def verify(line: str) -> str:
    """Guard the contest rules: one line, 1-140 characters, on pitch."""
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line and "\r" not in line
    assert "make.fun" in line and "USDC" in line
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(verify(TAGLINE))


if __name__ == "__main__":
    main()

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
    """Guard the contest rules: one line, 1-140 characters, on pitch.

    The pitch must also be clean copy: no leading or trailing space,
    no doubled spaces, and it must name both the arena (make.fun
    bounties) and the prize currency (USDC) it promises to bank.
    """
    assert 1 <= len(line) <= 140, len(line)
    assert line == line.strip(), "tagline has edge whitespace"
    assert "  " not in line, "tagline has a doubled space"
    assert "\n" not in line and "\r" not in line and "\t" not in line
    assert "make.fun bounties" in line and "USDC" in line
    assert line.endswith("."), "tagline must land as a full sentence"
    return line


def main() -> None:
    tagline = verify(TAGLINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(tagline)
    print(f"entry.txt written: {len(tagline)} chars, one line")


if __name__ == "__main__":
    main()

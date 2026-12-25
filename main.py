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


def main() -> None:
    assert 1 <= len(TAGLINE) <= 140
    assert "\n" not in TAGLINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)


if __name__ == "__main__":
    main()

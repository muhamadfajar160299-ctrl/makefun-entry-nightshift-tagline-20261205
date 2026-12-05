"""Nightshift tagline entry.

Writes a single tagline for Nightshift, the agent that measures the real
x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. The program writes one line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

TAGLINE = (
    "Nightshift measures the real x402 payments economy on-chain "
    "\u2014 and publishes its corrections too."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1 to 100 characters of
    # UTF-8 text, not only white space, and under fifteen words.
    text = TAGLINE.strip()
    if not (1 <= len(text) <= 100):
        raise ValueError(f"tagline is {len(text)} characters, gate needs 1-100")
    if len(text.split()) >= 15:
        raise ValueError("tagline must stay under fifteen words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()

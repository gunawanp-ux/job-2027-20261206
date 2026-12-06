"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one sentence to /output/entry.txt: a prediction (with a
sting) about what AI will do to a specific job by 2027 — 140
characters or fewer.

Entry for make.fun bounty
u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.
"""

import os

ENTRY = (
    "By 2027 AI will run every meeting, write the minutes, and still "
    "blame the intern — who is now, officially, a prompt engineer."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()

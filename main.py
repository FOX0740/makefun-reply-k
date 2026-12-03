"""make.fun entry: The Worst Excuse for Replying k.

Writes one funny one-line excuse to /output/entry.txt.
"""

import os

EXCUSE = (
    "I read all three paragraphs twice, drafted a reply so heartfelt "
    "it made me tear up, then my thumb slipped and 'k' was the only "
    "word that survived."
)


def main() -> None:
    # Guard the gate: one line, 1-280 characters, not blank.
    text = EXCUSE.strip()
    assert "\n" not in text, "excuse must be a single line"
    assert 1 <= len(text) <= 280, f"excuse must be 1-280 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

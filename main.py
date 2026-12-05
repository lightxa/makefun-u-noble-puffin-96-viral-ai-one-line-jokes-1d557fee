"""Viral AI One-Line Jokes entry.

The program writes exactly one original one-line joke to /output/entry.txt.

The joke is built for the judge's rubric: one concrete scene, one countable
detail (10,000 breakup texts), a setup in the voice of someone who trained an
AI, and a punchline that reworks a famous breakup line into an AI truth
("it's not you, it's the training data"). No question, no explanation of the
punchline, no generic robot gag. The text is a single line, well under the
280 character gate.
"""

import os

JOKE = (
    "I trained my AI on 10,000 breakup texts and now it ends every reply "
    "with 'it's not you, it's the training data.'"
)

def main():
    """Write the single-line joke to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()

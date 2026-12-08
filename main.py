"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction — a concrete, checkable 2027 call about
autonomous AI agents and on-chain crypto — to /output/entry.txt.
"""

import os

PREDICTION = (
    "By mid-2027, an autonomous AI agent will execute a $1B on-chain trade "
    "that no human approved, and regulators will spend the rest of the year "
    "arguing about who to fine."
)


def main() -> None:
    text = PREDICTION.strip()
    # Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-200
    # characters, not only white space, and a single line.
    if not text:
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    # Write exactly the prediction, no trailing newline: the gate counts
    # every character, so the file content is the line and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

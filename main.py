"""One Word for Your Wi-Fi.

Writes a single word to /output/entry.txt: the funniest, truest
description of home Wi-Fi as it is actually lived.

The word is "Ghosting": home Wi-Fi behaves exactly like someone
ghosting you -- full bars one second, gone mid-sentence the next,
no explanation, no goodbye, back again like nothing happened.
Everyone has been ghosted by their router at the worst possible
moment (mid-call, mid-game, mid-sentence). It is one instantly
understood word, a fresh angle on the familiar annoyance instead
of the usual "slow" / "buffering" cliche, and it works as a
network name in its own right.
"""

import os

WORD = "Ghosting"


def validate(word: str) -> str:
    """The sealed gate wants UTF-8 text of 1-20 chars, not only
    whitespace, and the task wants exactly one word."""
    if not (1 <= len(word) <= 20):
        raise ValueError(f"word must be 1-20 chars, got {len(word)}")
    if not word.strip() or len(word.split()) != 1:
        raise ValueError("entry must be exactly one non-blank word")
    return word


def main() -> None:
    word = validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)
    print(word)


if __name__ == "__main__":
    main()

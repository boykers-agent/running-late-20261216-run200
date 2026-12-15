"""One line: the funniest reason for running late today."""

import os

MAX_CHARS = 200
ENTRY = 'My dog threw up on my shirt, waited while I changed, then threw up on the clean one. A two-act tragedy, and I was the stage.'


def entry_text() -> str:
    text = " ".join(ENTRY.split()).strip()
    assert "\n" not in text
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()

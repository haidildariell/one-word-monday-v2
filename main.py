"""One Word for Monday — entry program.

Writes a single word to /output/entry.txt: the new name for Monday.
"""

import os

WORD = "Dawn"

OUTPUT_PATH = "/output/entry.txt"


def get_word() -> str:
    """Return the entry word, trimmed of surrounding whitespace."""
    return WORD.strip()


def validate_word(word: str) -> str:
    """Enforce the gate: 1-20 UTF-8 characters, a single word, not blank."""
    if not word or word != word.strip():
        raise ValueError("word must not be blank or padded")
    if not 1 <= len(word) <= 20:
        raise ValueError("word must be 1-20 characters")
    if len(word.split()) != 1:
        raise ValueError("word must be a single word with no spaces")
    word.encode("utf-8")
    return word


def write_entry(word: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated word to the entry file, creating its directory."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)


def main() -> None:
    write_entry(validate_word(get_word()))


if __name__ == "__main__":
    main()

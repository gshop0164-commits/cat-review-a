"""Your Cat's One-Line Review of Your Life Choices -- variant A (career).

A cat reviews its human quitting a steady job to "follow their passion".
The joke lands on the contrast: the cat naps all day and still owns the
house, while the human's big life plan earns exposure instead of money.

The program writes exactly one line (at most 199 characters) to
/output/entry.txt, the file the sealed scorer reads.
"""

import os

# The review, in the cat's own voice. 190 characters.
REVIEW = (
    "You quit a steady job to follow your passion, and passion pays in "
    "exposure. I sleep sixteen hours a day on your laptop and still own "
    "this house. Five stars for the sunbeam, one for the plan."
)

MAX_CHARS = 199
OUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def tidy(line: str) -> str:
    """Collapse stray whitespace and require a full final sentence."""
    cleaned = " ".join(line.split())
    if not cleaned.endswith((".", "!", "?")):
        cleaned += "."
    return cleaned


def check(line: str) -> str:
    """Enforce the gate: 1-199 characters of non-blank UTF-8 text."""
    cleaned = tidy(line)
    if not cleaned.strip():
        raise ValueError("review must not be blank")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"review is {len(cleaned)} chars, over the 199 limit")
    return cleaned


def main() -> None:
    line = check(REVIEW)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()

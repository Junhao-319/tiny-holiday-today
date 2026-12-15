"""Entry for make.fun bounty: Name a Tiny Holiday for Today.

Writes the entry text to /output/entry.txt (UTF-8, 1-140 characters).
ENTRY_OUT overrides the path for local testing only.
"""

import os

ENTRY = (
    "Houseplant Pep Talk Day: tell your saddest plant one true thing "
    "it did well this year, then water it slowly, like applause."
)


def main() -> None:
    # Guard the bounty limit locally so a future edit cannot silently
    # push the text past 140 characters and fail grading.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

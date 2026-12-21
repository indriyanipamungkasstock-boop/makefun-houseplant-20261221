"""Entry for make.fun: One Line From a Houseplant That Has Given Up.

Writes one line spoken by a houseplant that has quietly given up to
/output/entry.txt (UTF-8, one line, 1-160 characters).

The line's voice: deadpan and resigned. Its grievance is specific to a
houseplant — the new fern gets misted every morning while this plant is
only talked to. No winking, no stage directions. Python 3.13, standard
library only.
"""

import os

# One line, in the plant's own voice. First person, present tense, two
# short sentences: the favouritism, then the resignation.
ENTRY = "The new fern gets misted every morning. I get told to be resilient."


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-160")
    if "\n" in text or text != text.strip():
        raise SystemExit("entry must be a single clean line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()

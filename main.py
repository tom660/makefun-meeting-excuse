"""The Funniest Excuse for Missing a Meeting.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output), deterministically.
The brief caps the line at one English sentence, 20 words at most.
"""

import os

LINE = (
    "Sorry, I was so prepared for this meeting that I attended "
    "it yesterday, alone, and it went great."
)


def main() -> None:
    assert len(LINE.split()) <= 20, "entry line exceeds the 20-word cap"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""Your Houseplant's One-Line Review of You entry.

Writes a single line, at most 199 characters: the one-line performance
review a houseplant would write about its owner as a caretaker, in the
plant's own voice - honest about the watering, the light and the
neglect.

Standard library only. No network access at runtime: the line is a
fixed constant embedded below.
"""

import os

ENTRY_TEXT = (
    "You water me like a rumor — rarely, and only when guests are "
    "coming. You park me in the sun, then forget I exist until my "
    "leaves droop. I photosynthesize out of spite."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

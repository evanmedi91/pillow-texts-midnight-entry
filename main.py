"""Your pillow texts you at midnight.

Texting voice, one complaint only a pillow could make: being flipped
four times like a pancake, and it is not brunch.
"""

import os

ENTRY = (
    "u up? you've flipped me four times tonight — pick a side, "
    "I'm not a pancake and this isn't brunch."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        # Exactly one trailing newline, whatever ENTRY ends with.
        fh.write(ENTRY.rstrip("\n") + "\n")


if __name__ == "__main__":
    main()

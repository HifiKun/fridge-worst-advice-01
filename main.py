"""Your Fridge's Worst Advice: write the one line of terrible advice a
smart fridge gives its owner.

The program writes a single line to /output/entry.txt. The line is the
whole entry: it must read like advice the fridge itself gives its owner,
terrible advice delivered as honest help, funny on its own, in the
fridge's own voice. One sentence, no explanation of the joke.
"""

import os

LINE = (
    "I've kept that container at the back since March, but the green "
    "fuzz is just a little hat \u2014 eat it cold, standing up, so your "
    "stomach can't file a complaint."
)


def main() -> None:
    # The gate only accepts 1-280 characters of non-blank text on one line,
    # so refuse to write anything that would fail it instead of guessing.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise ValueError(
            f"entry line must be one line of 1-280 characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""The Fridge Texts at 3AM: write the one line the fridge texts its owner.

The line is lowercase texting voice, dry and observant: the fridge as
witness to a 3am diet relapse, keeping the secret - this time.
"""

import os

LINE = (
    "just watched you eat shredded cheese by the handful in my light. "
    "3am, day 4 of the diet. i won't tell. this time"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

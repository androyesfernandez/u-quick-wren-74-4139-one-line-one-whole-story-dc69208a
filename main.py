"""Write the winning one-line story to /output/entry.txt.

One line, one whole story: a fire, a hidden ledger, and a grandson
who discovers his own name — in his own boyhood hand — on the arsonist's list."""

import os

LINE = (
    "The night the mill burned, the foreman's daughter hid the ledger "
    "in the well behind the chapel; sixty years later her grandson "
    "pulled it up and found his own name listed as the arsonist, in "
    "handwriting he recognized as his boyhood hand."
)

OUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

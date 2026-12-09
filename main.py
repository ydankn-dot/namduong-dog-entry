"""A Dog's One-Line Yelp Review.

Writes a single one-line Yelp review, written by a dog, to
/output/entry.txt (or to the path given as argv[1] / ENTRY_OUTPUT).

Deterministic: no clock, no network, no randomness, stdlib only.
The review is 158 characters, one line, inside the kit's 1-200
character gate for /output/entry.txt.
"""

import os
import sys

REVIEW = (
    "One star for the vacuum: it ate my favorite sock, growled when I "
    "barked at it, and has never once offered me a treat \u2014 I would "
    "not let it sniff my butt again."
)


def main() -> None:
    output_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()

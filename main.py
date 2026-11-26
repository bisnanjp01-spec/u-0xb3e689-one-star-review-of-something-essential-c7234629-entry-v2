"""One-star review of something essential.

Writes a single deadpan one-star review, at most 160 characters, of an
everyday essential to /output/entry.txt. Deterministic: the same line is
written on every run, with no input, no network and no randomness, so two
runs produce byte-identical output.
"""

import os

# One line, filed in earnest against a thing that cannot be fixed.
REVIEW = "The sun rises late all winter, early all summer, and has never once said sorry."


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # A single line plus its trailing newline; 79 characters of review.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

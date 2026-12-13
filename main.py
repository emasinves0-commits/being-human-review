"""Entry program: writes the one-line review of being human.

The review is a single sentence of 25 words or fewer that closes with
its star rating, written as UTF-8 text to entry.txt.
"""

import os

REVIEW = (
    'The knees came pre-scuffed, warranty denied because '
    '"walking" counts as user error. ★☆☆☆☆'
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

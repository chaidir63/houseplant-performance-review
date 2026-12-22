"""Your Houseplant Writes Your Performance Review — make.fun entry.

Writes exactly one line to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters.
"""

import os

LINE = (
    "Water 6/10, light 6/10, neglect 7/10: owner repotted me during a "
    "meeting, lost three roots, and logged the incident as a successful "
    "cross-functional relocation."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.endswith(".")
    assert "\n" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

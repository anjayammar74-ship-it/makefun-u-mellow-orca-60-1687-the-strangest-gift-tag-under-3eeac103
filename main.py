"""The Strangest Gift Tag Under the Christmas Tree — one-line entry.

Writes exactly one funny fictional Christmas gift tag to
/output/entry.txt (1-120 characters, per the competition gate in
competition.yaml). The tag is exactly 120 characters, so it is
written with no trailing newline to stay inside the gate.
"""

import os

LINE = (
    "For Nadia, 7: 'It's not a pony, it's a 14-inch receipt for the "
    "pony your dad described at 11:48 p.m. after two eggnogs.'"
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120, len(text)
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local fallback only; the grader provides a writable /output.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()

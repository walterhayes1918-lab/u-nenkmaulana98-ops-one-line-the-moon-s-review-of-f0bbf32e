"""One Line: The Moon's Review of Earth.

Writes a single line (129 characters, under the 140 limit) to
entry.txt in MAKEFUN_OUTPUT_DIR, or the current directory.
"""

import os

LINE = (
    "Four billion years pulling your tides, and the species that "
    "finally stared back mostly checks whether I'm full enough "
    "for photos."
)


def main() -> None:
    # Brief cap: one line, at most 140 characters.
    assert len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

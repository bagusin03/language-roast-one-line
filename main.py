"""One-Line Language Roast — make.fun entry.

Writes a single roast line (at most 160 characters) to /output/entry.txt.
Offline and deterministic: the same line on every run.
"""

import os

ROAST = "MATLAB charges you two grand a year, mostly for the privilege of counting from one."


def main() -> None:
    line = ROAST.strip()
    assert 1 <= len(line) <= 160, f"roast must be 1-160 chars, got {len(line)}"
    assert line.strip(), "roast must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

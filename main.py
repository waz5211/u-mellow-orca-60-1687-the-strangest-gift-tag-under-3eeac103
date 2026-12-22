"""Wear It Guilty

A single fictional Christmas gift tag, written to /output/entry.txt.
"""

import os

LINE = (
    "To: Dad. From: The reindeer you hit in '09. "
    "I knitted this sweater myself. Wear it warm. Wear it guilty."
)


def main() -> None:
    assert len(LINE) <= 120, f"line is {len(LINE)} characters, over the 120 limit"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()

"""Write one deadpan excuse for being late to /output/entry.txt.

One line, one concrete twist, no setup: the punchline has to land
in two seconds, so the program only validates and writes LINE verbatim.
"""

import os

LINE = (
    "Sorry I'm late — I got stuck behind my own funeral procession "
    "and felt rude overtaking it."
)


def validate(line: str) -> None:
    """Enforce the single-line, clean-punchline shape the brief asks for."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert not any(ch in line for ch in "\n\r\t"), "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "  " not in line, "entry must not contain double spaces"


def main() -> None:
    validate(LINE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == LINE.encode("utf-8"), "byte round-trip mismatch"
    print(written.decode("utf-8"))


if __name__ == "__main__":
    main()

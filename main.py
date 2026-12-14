"""Write one deadpan excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — I got stuck behind my own funeral procession "
    "and felt rude overtaking it."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == LINE.encode("utf-8"), "byte round-trip mismatch"
    print(written.decode("utf-8"))


if __name__ == "__main__":
    main()

"""Late to Work Excuse: writes one line to /output/entry.txt."""

import os

LINE = 'My GPS and I had a disagreement about whether recalculating counts as a personality trait.'


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 200, "the entry must stay one short line"
    assert line.endswith("."), "the excuse should land as a complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

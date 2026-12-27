"""Smoke Detector Restaurant Review entry.

Writes one line: a kitchen smoke detector's review of a burnt dinner.
"""

import os

LINE = (
    "One star. I screamed over that chicken for six solid minutes, yet "
    "it arrived black outside, raw inside, and seasoned only with panic, "
    "charcoal, and a dusting of ceiling soot."
)


def output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        return "./output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()

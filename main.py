"""Write one technically-true excuse for being late."""

import os

LINE = (
    "Sorry I'm late — blame Einstein: the faster I hurried, "
    "the slower my clock ticked, so by my watch I'm early."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 180, len(LINE)
    # Special relativity: a moving clock ticks slower than a stationary
    # one, so the hurrying speaker's watch really does read earlier.
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

"""A bus explains why it rolled past, variant three."""

import os

ENTRY = (
    "I would have stopped, but my driver was nodding at his phone "
    "like it owed him money and I, a twelve ton bus with no hands, "
    "could only sigh through my air brakes as we rolled past your heroic wave."
)


def main():
    assert 1 <= len(ENTRY) < 280
    assert ENTRY.endswith(".")
    assert sum(ENTRY.count(mark) for mark in ".!?") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

"""One-sentence entry: a bus explains why it drove past the stop."""

import os

ENTRY = 'I would have stopped, but my driver was nodding at his phone like it owed him money and I, a twelve ton bus with no hands, could only sigh through my air brakes as we rolled past your heroic wave.'


def main() -> None:
    assert 1 <= len(ENTRY) < 280, len(ENTRY)
    assert ENTRY.endswith(".")
    assert sum(ENTRY.count(mark) for mark in ".!?") == 1, "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

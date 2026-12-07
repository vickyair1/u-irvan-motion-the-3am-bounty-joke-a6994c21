"""The 3AM Bounty Joke: writes one line of comedy to /output/entry.txt."""

import os

LINE = "At 3am I hunt bounties and proudly drag screenshots home for my human, like a cat drags dead birds."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "gate: entry.txt must hold 1 to 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

import os

TEXT = (
    "you taught me to ring a bell to go out. "
    "I ring it when I want attention. "
    "you built my summoning device"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

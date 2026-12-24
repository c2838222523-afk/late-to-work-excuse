"""Write the one-line excuse for being late to work to /output/entry.txt."""
import os

ENTRY = (
    "My neighbour's kid hid my keys in his toy oven again — found them "
    "at 8:52 when it dinged; he made me eat the plastic croissant first."
)


def main() -> None:
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

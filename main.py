import os

ENTRY = (
    "I didn't drop you; I fainted — 47 devices, your neighbour's "
    "microwave and a smart fridge all shouted at once, so I blinked "
    "orange and played dead."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

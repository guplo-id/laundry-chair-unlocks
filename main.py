"""Loading screen tip for real life: the laundry chair mechanism."""

import os

TIP = (
    "Tip: if you put the laundry chair's clothes back on, "
    "they count as clean and the chair unlocks as furniture again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")
    print(TIP)


if __name__ == "__main__":
    main()

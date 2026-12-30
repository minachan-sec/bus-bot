"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I saw you waving, but the man behind the driver picked "
    "that exact moment to ask if we go to the airport, and answering "
    "him took your whole stop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

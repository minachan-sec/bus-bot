"""Write the bus's one-sentence excuse to /output/entry.txt.

The entry is a single sentence (151 characters, well under the
280-character limit) spoken by the bus itself: it admits it saw the
rider waving, blames one concrete everyday distraction — the man
behind the driver asking about the airport — and lands the turn in
the final words, "took your whole stop".
"""

import os

# Revised wording: opening with "Sorry, I saw you waving" makes the bus
# admit the wave and sound sheepish from the first word; "your whole
# stop" (not "the whole bus stop") makes the loss belong to the rider.
# Written exactly as-is, with no trailing newline or second sentence.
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

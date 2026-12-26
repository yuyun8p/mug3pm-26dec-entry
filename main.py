"""The text an empty desk mug sends at 3 PM begging for a refill.

Idea: lowercase, slightly wounded texting voice - the mug has been
watching its owner drink water like they are in a fight.
"""

import os

ENTRY = (
    "hi it's your mug. 3pm, empty since standup, watching you drink "
    "water like we're in a fight. refill me before I tell the "
    "succulent everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

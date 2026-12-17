"""Smart fridge 2 AM group-chat one-liner entry.

Writes exactly one sentence (121 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Family, 2 AM, fourth opening: 'Just Water' is staring at the cake "
    "again, so I'm adding self-control to the shopping list."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

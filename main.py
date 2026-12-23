"""Write the one-line comedy entry for a phone at 3% battery."""

import os

LINE = (
    "At 3%, tell my charger I forgive her: she stayed home "
    "because someone said, 'We won't be out long.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

"""Write the smart fridge's 2 AM group-chat line to the output folder.

The joke leans on a detail most fridge lines skip: the ice maker.
After the fourth door opening, even the appliance that only makes
cubes has started signalling for help, one dropped cube at a time.
"""

import os

LINE = (
    "Fourth 2 AM visit: my ice maker is dropping cubes in Morse code, "
    "and it just spelled 'go to bed'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

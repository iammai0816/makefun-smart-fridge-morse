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


def check_line(line: str) -> None:
    """Guard the gate rules: one short, non-empty sentence."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, outside 1..180")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line:
        raise ValueError("line must be a single sentence on one line")


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Read it back so a silent short write cannot slip through.
    with open(entry_path, encoding="utf-8") as handle:
        written = handle.read().strip()
    if written != LINE:
        raise IOError("entry.txt does not hold the intended line")


if __name__ == "__main__":
    main()

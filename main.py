"""The battery's last text to its charger.

Entry for the make.fun bounty
u-alven-the-battery-s-last-text-to-its-charger-4278cfab.

The text: the battery waited all day while the charger sat in
the car. At 1% it sends one final message — and the turn lands
in the last words: the phone has already ordered a replacement,
so the battery's goodbye goes not to the charger but to the
cable it loved. Jealous, needy, a little spiteful: exactly the
voice of something a person would type to a charger.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "I waited all day while you sat in the car. I'm at 1%. "
    "The phone already ordered my replacement. "
    "Tell the cable I loved it."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

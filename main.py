"""Describe Your Cat in One Line.

Writes one line (<= 200 chars) describing the cat to /output/entry.txt.
"""

import os

ENTRY = "Milo, a fat orange tabby with one torn ear, steals my chair at 4 a.m., screams at the fridge until it opens, then naps on my keyboard after knocking my fern off the shelf — twice."

assert 1 <= len(ENTRY) <= 200, f"ENTRY must be 1-200 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

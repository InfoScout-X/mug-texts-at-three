"""Empty Mug, 3 PM: One Text, 160 Characters.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = "hi. it's your mug. 3 p.m., still empty, watching you yawn at a spreadsheet like I didn't carry you through the 9 a.m. meeting."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: lowercase texting voice plus the 9 a.m. receipt gives the mug a memory, not just a thirst.

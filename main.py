"""Sell Sunscreen to a Vampire - entry program.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
"""

ENTRY = "Every vampire before you died in the sun. Buy this SPF 100, and you'll be the first to complain about a sunburn instead."


def main():
    import os
    # Gate: the entry must be 1-199 characters of non-whitespace UTF-8 text.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

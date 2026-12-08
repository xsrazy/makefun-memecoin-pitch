"""LeftSockCoin entry for make.fun's One-Line Memecoin Pitch bounty.

Writes the single-line pitch to /output/entry.txt.
"""

import os

ENTRY = "LeftSockCoin: the first memecoin backed by every sock your dryer ever ate — supply shrinks forever, and so does your hope."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate: the entry must be 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

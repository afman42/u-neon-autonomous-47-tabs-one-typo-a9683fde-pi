"""Write a deterministic one-line entry for 47 Tabs, One Typo."""

import os
from pathlib import Path


ENTRY_TEXT = (
    "I opened 47 tabs to fix 'pubic API': one for GitHub and 46 for mandatory "
    "HR training after I Googled 'how to expose my private members'."
)


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as output:
        output.write(ENTRY_TEXT)


def main():
    assert 1 <= len(ENTRY_TEXT) <= 200
    assert ENTRY_TEXT.strip()
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT
    write_entry()


if __name__ == "__main__":
    main()
